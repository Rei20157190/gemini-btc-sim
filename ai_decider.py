"""Gemini API (google-genai SDK) structured trading decision module."""

from __future__ import annotations

import json
import logging
import statistics
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Literal, Optional

from google import genai
from google.genai import types
from pydantic import BaseModel, Field

import config

logger = logging.getLogger("crypto_sim")

FALLBACK_ERROR_MARKERS = (
    "429",
    "RESOURCE_EXHAUSTED",
    "quota",
    "rate limit",
    "503",
    "UNAVAILABLE",
    "overloaded",
    "404",
    "NOT_FOUND",
)


class TradeDecision(BaseModel):
    """Structured output schema returned by Gemini."""

    action: Literal["BUY", "SELL", "HOLD"] = Field(
        description="Trading action to take: BUY, SELL, or HOLD."
    )
    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence score between 0.0 and 1.0.",
    )
    stop_loss_jpy: Optional[float] = Field(
        default=None,
        description="Optional suggested stop-loss price in JPY.",
    )
    take_profit_jpy: Optional[float] = Field(
        default=None,
        description="Optional suggested take-profit price in JPY.",
    )
    reason: str = Field(
        description="Concise explanation for the decision (in Japanese, <= 120 chars)."
    )


class AIDeciderError(RuntimeError):
    """Raised when Gemini API decision generation fails."""


SYSTEM_INSTRUCTION = (
    "You are a patient, high-conviction BTC/JPY swing trader focused on beating round-trip trading costs (~0.28%). "
    "Overtrading destroys returns via fees; aim for high-quality setups (only 1-4 trades per day) with larger profit targets (+1.5% to +2.5%). "
    "Analyze ALL provided signals together: "
    "1) Higher timeframe (1hour trend, RSI14, MACD histogram) for macro direction; "
    "2) 15-minute indicators (SMA5, SMA20, RSI14, MACD, Bollinger Bands position_pct, ATR14 volatility, volume_ratio_20); "
    "3) Latest crypto news_headlines (avoid BUY on breaking severe negative shock news); "
    "4) Current portfolio state and unrealized_pnl_pct. "
    "Strict trading rules: "
    "- When holding cash (btc_amount == 0): "
    "  * NEVER choose BUY when 1hour trend is DOWNTREND (no catching falling knives). "
    "  * Choose BUY ONLY when 1hour trend is UPTREND (or strong SIDEWAYS breakout with positive 1h MACD) "
    "AND 15-minute momentum confirms (SMA5 > SMA20, MACD histogram > 0, RSI14 between 40 and 66, Bollinger position_pct < 82%). "
    "  * Whenever choosing BUY, ALWAYS set wide swing levels: "
    "stop_loss_jpy about 1.0%–1.5% below price (approx 2.0x ATR14) and "
    "take_profit_jpy about 1.8%–2.8% above price (approx 3.5x ATR14, keeping reward/risk >= 1.8). "
    "- When holding BTC (btc_amount > 0): "
    "  * Be patient and let winners run! Do NOT take tiny profits (+0.3% to +1.0%) and do NOT panic-sell on minor pullbacks. "
    "  * Choose SELL ONLY when (a) unrealized_pnl_pct >= +1.5% AND momentum clearly fades (RSI14 > 70 or MACD histogram turning negative), "
    "OR (b) the 1hour trend has flipped to DOWNTREND confirming macro breakdown. "
    "  * Otherwise HOLD and let the 10-second watcher enforce stop_loss_jpy and take_profit_jpy automatically. "
    "- Return valid JSON strictly matching the schema."
)


def apply_safety_guards(
    decision: TradeDecision,
    cash_jpy: float,
    btc_amount: float,
    min_trade_jpy: float = config.MIN_TRADE_JPY,
    higher_tf_trend: str | None = None,
) -> tuple[TradeDecision, str]:
    """Enforce spot-trading balance and trend-safety constraints.

    Returns (safe_decision, requested_action).
    If BUY is requested without enough JPY, during a 1h DOWNTREND, or SELL is
    requested with 0 BTC, safely falls back to HOLD.
    """
    requested = decision.action

    if decision.action == "BUY" and cash_jpy < min_trade_jpy:
        return (
            TradeDecision(
                action="HOLD",
                confidence=decision.confidence,
                stop_loss_jpy=decision.stop_loss_jpy,
                take_profit_jpy=decision.take_profit_jpy,
                reason=f"[安全フォールバック: 現金残高不足({cash_jpy:.1f}円)] {decision.reason}",
            ),
            requested,
        )

    if decision.action == "BUY" and higher_tf_trend == "DOWNTREND":
        return (
            TradeDecision(
                action="HOLD",
                confidence=decision.confidence,
                stop_loss_jpy=None,
                take_profit_jpy=None,
                reason=f"[安全ガード: 1時間足下落トレンド中のBUY禁止] {decision.reason}",
            ),
            requested,
        )

    if decision.action == "SELL" and btc_amount <= 1e-10:
        return (
            TradeDecision(
                action="HOLD",
                confidence=decision.confidence,
                stop_loss_jpy=decision.stop_loss_jpy,
                take_profit_jpy=decision.take_profit_jpy,
                reason=f"[安全フォールバック: BTC保有量0] {decision.reason}",
            ),
            requested,
        )

    return decision, requested


def _build_prompt(market_snapshot: dict[str, Any], portfolio_state: dict[str, Any]) -> str:
    last_price = market_snapshot["ticker"]["last"]
    cash_jpy = float(portfolio_state["cash_jpy"])
    btc_amount = float(portfolio_state["btc_amount"])
    avg_entry = float(portfolio_state.get("avg_entry_price_jpy", 0.0))
    total_equity = cash_jpy + btc_amount * last_price
    unrealized_pnl_pct: Optional[float] = None
    if btc_amount > 1e-10 and avg_entry > 0:
        unrealized_pnl_pct = round(((last_price - avg_entry) / avg_entry) * 100.0, 3)

    context = {
        "fee_rate": config.FEE_RATE,
        "portfolio": {
            "cash_jpy": round(cash_jpy, 2),
            "btc_amount": round(btc_amount, 8),
            "avg_entry_price_jpy": round(avg_entry, 2),
            "total_equity_jpy": round(total_equity, 2),
            "unrealized_pnl_pct": unrealized_pnl_pct,
            "last_stop_loss_jpy": portfolio_state.get("last_stop_loss_jpy"),
            "last_take_profit_jpy": portfolio_state.get("last_take_profit_jpy"),
        },
        "market": market_snapshot,
    }
    return (
        "以下のBTC/JPY市場データと現在の仮想ポートフォリオを確認し、"
        "今回のアクション（BUY / SELL / HOLD）をJSON形式で判定してください。\n\n"
        f"{json.dumps(context, ensure_ascii=False, indent=2)}"
    )


def _should_fallback(exc: Exception) -> bool:
    msg = str(exc).lower()
    return any(marker.lower() in msg for marker in FALLBACK_ERROR_MARKERS)


def _build_model_chain(primary: str, fallbacks: list[str] | None) -> list[str]:
    chain: list[str] = []
    for m in [primary, *(fallbacks or [])]:
        if m and m not in chain:
            chain.append(m)
    return chain


def _short_model_name(model_name: str) -> str:
    return model_name.replace("gemini-4-", "").replace("gemini-", "").capitalize()


def _call_model_with_fallback(
    client: genai.Client,
    prompt: str,
    model: str,
    fallback_models: list[str] | None = None,
) -> tuple[TradeDecision, str]:
    """Call Gemini API for a single model with automatic fallback and parsing."""
    candidates = _build_model_chain(
        model,
        config.GEMINI_FALLBACK_MODELS if fallback_models is None else fallback_models,
    )
    response = None
    used_model = candidates[0]
    last_exc: Exception | None = None

    for idx, candidate in enumerate(candidates):
        used_model = candidate
        gen_config_kwargs: dict[str, Any] = {
            "system_instruction": SYSTEM_INSTRUCTION,
            "response_mime_type": "application/json",
            "response_schema": TradeDecision,
        }
        if not candidate.startswith("gemini-4"):
            gen_config_kwargs["temperature"] = 0.2

        try:
            response = client.models.generate_content(
                model=candidate,
                contents=prompt,
                config=types.GenerateContentConfig(**gen_config_kwargs),
            )
            if idx > 0:
                logger.warning("Switched Gemini model via fallback: %s -> %s", candidates[0], candidate)
            break
        except Exception as exc:
            last_exc = exc
            has_next = idx + 1 < len(candidates)
            if has_next and _should_fallback(exc):
                logger.warning(
                    "Model %s failed (%s); automatically switching to %s...",
                    candidate,
                    str(exc)[:140],
                    candidates[idx + 1],
                )
                continue
            raise AIDeciderError(f"Gemini API request failed ({candidate}): {exc}") from exc

    if response is None:
        raise AIDeciderError(f"All Gemini models failed: {last_exc}")

    parsed: Optional[TradeDecision] = None
    if getattr(response, "parsed", None) is not None:
        raw_parsed = response.parsed
        parsed = raw_parsed if isinstance(raw_parsed, TradeDecision) else TradeDecision.model_validate(raw_parsed)
    elif getattr(response, "text", None):
        try:
            parsed = TradeDecision.model_validate_json(response.text)
        except Exception as exc:
            raise AIDeciderError(f"Failed to parse Gemini JSON output: {exc}") from exc

    if parsed is None:
        raise AIDeciderError("Gemini API returned an empty decision.")

    return parsed, used_model


def decide_trade(
    market_snapshot: dict[str, Any],
    portfolio_state: dict[str, Any],
    api_key: str = config.GEMINI_API_KEY,
    model: str = config.GEMINI_MODEL,
    fallback_models: list[str] | None = None,
) -> tuple[TradeDecision, str]:
    """Call Gemini API with structured output, automatic model fallback, and safety guards."""
    if not api_key:
        raise AIDeciderError(
            "GEMINI_API_KEY が設定されていません。環境変数または .env に設定してください。"
        )

    prompt = _build_prompt(market_snapshot, portfolio_state)
    client = genai.Client(api_key=api_key)
    parsed, used_model = _call_model_with_fallback(client, prompt, model, fallback_models)
    parsed = parsed.model_copy(update={"reason": f"[{used_model}] {parsed.reason}"})

    higher_tf_trend = (market_snapshot.get("higher_timeframe") or {}).get("trend")
    return apply_safety_guards(
        decision=parsed,
        cash_jpy=float(portfolio_state["cash_jpy"]),
        btc_amount=float(portfolio_state["btc_amount"]),
        higher_tf_trend=higher_tf_trend,
    )


def decide_trade_ensemble(
    market_snapshot: dict[str, Any],
    portfolio_state: dict[str, Any],
    api_key: str = config.GEMINI_API_KEY,
    models: list[str] | None = None,
    min_votes: int = config.GEMINI_ENSEMBLE_MIN_VOTES,
) -> tuple[TradeDecision, str]:
    """Run multiple frontier Gemini models in parallel and decide by majority vote."""
    if not api_key:
        raise AIDeciderError(
            "GEMINI_API_KEY が設定されていません。環境変数または .env に設定してください。"
        )

    voter_models = models or config.GEMINI_ENSEMBLE_MODELS
    if len(voter_models) <= 1:
        return decide_trade(market_snapshot, portfolio_state, api_key=api_key, model=voter_models[0])

    prompt = _build_prompt(market_snapshot, portfolio_state)
    client = genai.Client(api_key=api_key)

    votes: list[tuple[str, str, TradeDecision]] = []
    errors: list[str] = []

    with ThreadPoolExecutor(max_workers=len(voter_models)) as pool:
        futures = {
            m: pool.submit(_call_model_with_fallback, client, prompt, m, config.GEMINI_FALLBACK_MODELS)
            for m in voter_models
        }
        for m, fut in futures.items():
            try:
                dec, used_m = fut.result()
                votes.append((m, used_m, dec))
            except Exception as exc:
                errors.append(f"{m}: {exc}")
                logger.warning("Ensemble voter %s failed: %s", m, exc)

    if not votes:
        raise AIDeciderError(f"All ensemble voters failed: {'; '.join(errors)}")

    # Count votes per action
    action_counts = {"BUY": 0, "SELL": 0, "HOLD": 0}
    for _, _, dec in votes:
        action_counts[dec.action] += 1

    required = min(min_votes, len(votes))
    final_action: Literal["BUY", "SELL", "HOLD"] = "HOLD"
    if action_counts["BUY"] >= required and action_counts["BUY"] > action_counts["SELL"]:
        final_action = "BUY"
    elif action_counts["SELL"] >= required and action_counts["SELL"] > action_counts["BUY"]:
        final_action = "SELL"

    matching = [dec for _, _, dec in votes if dec.action == final_action]
    if not matching:
        matching = [dec for _, _, dec in votes]

    avg_conf = round(sum(d.confidence for d in matching) / len(matching), 3)
    sl_vals = [d.stop_loss_jpy for d in matching if d.stop_loss_jpy is not None]
    tp_vals = [d.take_profit_jpy for d in matching if d.take_profit_jpy is not None]
    med_sl = round(statistics.median(sl_vals), 0) if sl_vals else None
    med_tp = round(statistics.median(tp_vals), 0) if tp_vals else None

    vote_summary = ", ".join(f"{_short_model_name(used)}:{dec.action}" for _, used, dec in votes)
    lead_reason = max(matching, key=lambda d: d.confidence).reason
    reason = f"[合議 {action_counts[final_action]}/{len(votes)} {final_action} ({vote_summary})] {lead_reason}"

    aggregated = TradeDecision(
        action=final_action,
        confidence=avg_conf,
        stop_loss_jpy=med_sl,
        take_profit_jpy=med_tp,
        reason=reason,
    )

    higher_tf_trend = (market_snapshot.get("higher_timeframe") or {}).get("trend")
    return apply_safety_guards(
        decision=aggregated,
        cash_jpy=float(portfolio_state["cash_jpy"]),
        btc_amount=float(portfolio_state["btc_amount"]),
        higher_tf_trend=higher_tf_trend,
    )


def decide_trade_mock(
    market_snapshot: dict[str, Any],
    portfolio_state: dict[str, Any],
) -> tuple[TradeDecision, str]:
    """Deterministic rule-based mock decider for offline / no-API-key testing."""
    indicators = market_snapshot["indicators"]
    last_price = float(market_snapshot["ticker"]["last"])
    sma_5 = indicators.get("sma_5")
    sma_20 = indicators.get("sma_20")
    rsi_14 = indicators.get("rsi_14")

    action: Literal["BUY", "SELL", "HOLD"] = "HOLD"
    confidence = 0.5
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    reason = "モック判定: 明確なシグナルなしのため様子見"

    if sma_5 is not None and sma_20 is not None and rsi_14 is not None:
        if sma_5 > sma_20 and rsi_14 < 65:
            action = "BUY"
            confidence = 0.65
            stop_loss = round(last_price * 0.98, 0)
            take_profit = round(last_price * 1.03, 0)
            reason = f"モック判定: SMA5({sma_5:.0f})>SMA20({sma_20:.0f})・RSI({rsi_14:.1f})のため買い"
        elif sma_5 < sma_20 and rsi_14 > 35:
            action = "SELL"
            confidence = 0.65
            reason = f"モック判定: SMA5({sma_5:.0f})<SMA20({sma_20:.0f})・RSI({rsi_14:.1f})のため売り"

    decision = TradeDecision(
        action=action,
        confidence=confidence,
        stop_loss_jpy=stop_loss,
        take_profit_jpy=take_profit,
        reason=reason,
    )
    higher_tf_trend = (market_snapshot.get("higher_timeframe") or {}).get("trend")
    return apply_safety_guards(
        decision=decision,
        cash_jpy=float(portfolio_state["cash_jpy"]),
        btc_amount=float(portfolio_state["btc_amount"]),
        higher_tf_trend=higher_tf_trend,
    )
