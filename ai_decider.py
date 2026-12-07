"""Gemini API (google-genai SDK) structured trading decision module."""

from __future__ import annotations

import json
from typing import Any, Literal, Optional

from google import genai
from google.genai import types
from pydantic import BaseModel, Field

import config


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
    "You are a disciplined spot cryptocurrency trading assistant for BTC/JPY paper trading. "
    "Evaluate the provided market snapshot, technical indicators (SMA5, SMA20, RSI14), "
    "trading fee rate, and current portfolio state. "
    "Avoid overtrading because each trade incurs a fee. "
    "Only choose BUY when holding JPY cash and upside momentum/value is favorable. "
    "Only choose SELL when holding BTC and taking profit or cutting loss is appropriate. "
    "Otherwise choose HOLD. Return valid JSON strictly matching the schema."
)


def apply_safety_guards(
    decision: TradeDecision,
    cash_jpy: float,
    btc_amount: float,
    min_trade_jpy: float = config.MIN_TRADE_JPY,
) -> tuple[TradeDecision, str]:
    """Enforce spot-trading balance constraints.

    Returns (safe_decision, requested_action).
    If BUY is requested without enough JPY or SELL is requested with 0 BTC,
    safely falls back to HOLD.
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


def decide_trade(
    market_snapshot: dict[str, Any],
    portfolio_state: dict[str, Any],
    api_key: str = config.GEMINI_API_KEY,
    model: str = config.GEMINI_MODEL,
) -> tuple[TradeDecision, str]:
    """Call Gemini API with structured output and apply safety guards."""
    if not api_key:
        raise AIDeciderError(
            "GEMINI_API_KEY が設定されていません。環境変数または .env に設定してください。"
        )

    prompt = _build_prompt(market_snapshot, portfolio_state)

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                response_mime_type="application/json",
                response_schema=TradeDecision,
                temperature=0.2,
            ),
        )
    except Exception as exc:
        raise AIDeciderError(f"Gemini API request failed: {exc}") from exc

    parsed: Optional[TradeDecision] = None
    if getattr(response, "parsed", None) is not None:
        raw_parsed = response.parsed
        if isinstance(raw_parsed, TradeDecision):
            parsed = raw_parsed
        else:
            parsed = TradeDecision.model_validate(raw_parsed)
    elif getattr(response, "text", None):
        try:
            parsed = TradeDecision.model_validate_json(response.text)
        except Exception as exc:
            raise AIDeciderError(f"Failed to parse Gemini JSON output: {exc}") from exc

    if parsed is None:
        raise AIDeciderError("Gemini API returned an empty decision.")

    return apply_safety_guards(
        decision=parsed,
        cash_jpy=float(portfolio_state["cash_jpy"]),
        btc_amount=float(portfolio_state["btc_amount"]),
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
    return apply_safety_guards(
        decision=decision,
        cash_jpy=float(portfolio_state["cash_jpy"]),
        btc_amount=float(portfolio_state["btc_amount"]),
    )
