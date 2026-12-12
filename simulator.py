"""24-hour BTC/JPY paper trading simulator with real-time price watching & Gemini AI trading."""

from __future__ import annotations

import argparse
import csv
import json
import logging
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import config
from ai_decider import TradeDecision, decide_trade, decide_trade_mock
from market_data import fetch_market_snapshot, fetch_ticker

JST = timezone(timedelta(hours=9))

CSV_HEADERS = [
    "timestamp",
    "action",
    "requested_action",
    "price_jpy",
    "btc_qty",
    "fee_jpy",
    "cash_jpy",
    "btc_amount",
    "total_equity_jpy",
    "confidence",
    "stop_loss_jpy",
    "take_profit_jpy",
    "reason",
]

PRICE_LOG_HEADERS = [
    "timestamp",
    "price_jpy",
    "cash_jpy",
    "btc_amount",
    "total_equity_jpy",
    "event",
]


def setup_logging() -> logging.Logger:
    logger = logging.getLogger("crypto_sim")
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")

    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    file_handler = logging.FileHandler(config.LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


def default_state() -> dict[str, Any]:
    return {
        "cash_jpy": float(config.INITIAL_BALANCE_JPY),
        "btc_amount": 0.0,
        "avg_entry_price_jpy": 0.0,
        "last_stop_loss_jpy": None,
        "last_take_profit_jpy": None,
        "peak_bid_jpy": None,
        "last_buy_at": None,
        "last_sell_at": None,
        "updated_at": datetime.now(JST).isoformat(),
    }


def load_state(state_file: Path = config.STATE_FILE) -> dict[str, Any]:
    if not state_file.exists():
        state = default_state()
        save_state(state, state_file)
        return state

    with state_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    state = default_state()
    state.update(data)
    state["cash_jpy"] = max(0.0, float(state["cash_jpy"]))
    state["btc_amount"] = max(0.0, float(state["btc_amount"]))
    state["avg_entry_price_jpy"] = max(0.0, float(state["avg_entry_price_jpy"]))
    return state


def save_state(state: dict[str, Any], state_file: Path = config.STATE_FILE) -> None:
    state["updated_at"] = datetime.now(JST).isoformat()
    tmp_file = state_file.with_suffix(".json.tmp")
    with tmp_file.open("w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
    tmp_file.replace(state_file)


def append_trade_log(row: dict[str, Any], csv_file: Path = config.TRADES_CSV_FILE) -> None:
    file_exists = csv_file.exists() and csv_file.stat().st_size > 0
    with csv_file.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_HEADERS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)


def append_price_log(
    price_jpy: float,
    state: dict[str, Any],
    event: str = "WATCH",
    csv_file: Path = config.PRICE_LOG_CSV_FILE,
    bid_price_jpy: float | None = None,
) -> None:
    file_exists = csv_file.exists() and csv_file.stat().st_size > 0
    valuation_price = bid_price_jpy if bid_price_jpy is not None else price_jpy
    total_equity = float(state["cash_jpy"]) + float(state["btc_amount"]) * valuation_price
    row = {
        "timestamp": datetime.now(JST).isoformat(),
        "price_jpy": round(price_jpy, 2),
        "cash_jpy": round(float(state["cash_jpy"]), 2),
        "btc_amount": round(float(state["btc_amount"]), 8),
        "total_equity_jpy": round(total_equity, 2),
        "event": event,
    }
    with csv_file.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=PRICE_LOG_HEADERS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)


def execute_decision(
    state: dict[str, Any],
    decision: TradeDecision,
    requested_action: str,
    price_jpy: float,
    fee_rate: float = config.FEE_RATE,
    ask_price_jpy: float | None = None,
    bid_price_jpy: float | None = None,
    slippage_rate: float = config.SLIPPAGE_RATE,
    bypass_min_hold: bool = False,
) -> dict[str, Any]:
    """Execute BUY / SELL / HOLD with realistic bitbank bid/ask spread, slippage, and Taker fee."""
    cash_jpy = max(0.0, float(state["cash_jpy"]))
    btc_amount = max(0.0, float(state["btc_amount"]))
    avg_entry = max(0.0, float(state["avg_entry_price_jpy"]))

    ask_px = ask_price_jpy if (ask_price_jpy is not None and ask_price_jpy > 0) else price_jpy
    bid_px = bid_price_jpy if (bid_price_jpy is not None and bid_price_jpy > 0) else price_jpy

    executed_action = decision.action
    exec_price = price_jpy
    btc_qty = 0.0
    fee_jpy = 0.0

    if executed_action == "BUY" and cash_jpy >= config.MIN_TRADE_JPY and ask_px > 0:
        # Realistic re-entry cooldown after a recent SELL to avoid whipsaw fee bleed
        last_sell_at = state.get("last_sell_at")
        if last_sell_at and config.REENTRY_COOLDOWN_SECONDS > 0:
            try:
                elapsed_since_sell = (datetime.now(JST) - datetime.fromisoformat(str(last_sell_at))).total_seconds()
                if elapsed_since_sell < config.REENTRY_COOLDOWN_SECONDS:
                    executed_action = "HOLD"
                    decision = decision.model_copy(
                        update={
                            "reason": f"[再エントリー待機({int(elapsed_since_sell)}s/{config.REENTRY_COOLDOWN_SECONDS}s)] {decision.reason}"
                        }
                    )
            except Exception:
                pass

    if executed_action == "SELL" and btc_amount > 1e-10 and bid_px > 0 and not bypass_min_hold:
        # Prevent premature discretionary panic-sell right after buying (auto SL/TP bypasses this)
        last_buy_at = state.get("last_buy_at")
        if last_buy_at and config.MIN_HOLD_SECONDS > 0:
            try:
                elapsed_since_buy = (datetime.now(JST) - datetime.fromisoformat(str(last_buy_at))).total_seconds()
                if elapsed_since_buy < config.MIN_HOLD_SECONDS:
                    executed_action = "HOLD"
                    decision = decision.model_copy(
                        update={
                            "reason": f"[最低保有期間中({int(elapsed_since_buy)}s/{config.MIN_HOLD_SECONDS}s)] {decision.reason}"
                        }
                    )
            except Exception:
                pass

    if executed_action == "BUY" and cash_jpy >= config.MIN_TRADE_JPY and ask_px > 0:
        exec_price = ask_px * (1.0 + slippage_rate)
        spend_jpy = cash_jpy
        fee_jpy = spend_jpy * fee_rate
        net_jpy = max(0.0, spend_jpy - fee_jpy)
        btc_qty = net_jpy / exec_price

        total_cost = btc_amount * avg_entry + spend_jpy
        new_btc_amount = btc_amount + btc_qty
        avg_entry = total_cost / new_btc_amount if new_btc_amount > 0 else 0.0

        btc_amount = new_btc_amount
        cash_jpy = 0.0
        state["last_stop_loss_jpy"] = decision.stop_loss_jpy
        state["last_take_profit_jpy"] = decision.take_profit_jpy
        state["peak_bid_jpy"] = round(bid_px, 2)
        state["last_buy_at"] = datetime.now(JST).isoformat()

    elif executed_action == "SELL" and btc_amount > 1e-10 and bid_px > 0:
        exec_price = bid_px * (1.0 - slippage_rate)
        btc_qty = btc_amount
        gross_jpy = btc_qty * exec_price
        fee_jpy = gross_jpy * fee_rate
        net_jpy = max(0.0, gross_jpy - fee_jpy)

        cash_jpy += net_jpy
        btc_amount = 0.0
        avg_entry = 0.0
        state["last_stop_loss_jpy"] = None
        state["last_take_profit_jpy"] = None
        state["peak_bid_jpy"] = None
        state["last_sell_at"] = datetime.now(JST).isoformat()

    else:
        executed_action = "HOLD"
        if btc_amount > 1e-10:
            if decision.stop_loss_jpy is not None:
                state["last_stop_loss_jpy"] = decision.stop_loss_jpy
            if decision.take_profit_jpy is not None:
                state["last_take_profit_jpy"] = decision.take_profit_jpy

    # Enforce strict non-negative invariants
    state["cash_jpy"] = round(max(0.0, cash_jpy), 4)
    state["btc_amount"] = round(max(0.0, btc_amount), 8)
    state["avg_entry_price_jpy"] = round(max(0.0, avg_entry), 2)

    # Mark-to-market liquidation equity evaluated at current bid price
    total_equity_jpy = state["cash_jpy"] + state["btc_amount"] * bid_px

    return {
        "timestamp": datetime.now(JST).isoformat(),
        "action": executed_action,
        "requested_action": requested_action,
        "price_jpy": round(exec_price, 2),
        "btc_qty": round(btc_qty, 8),
        "fee_jpy": round(fee_jpy, 4),
        "cash_jpy": round(state["cash_jpy"], 2),
        "btc_amount": round(state["btc_amount"], 8),
        "total_equity_jpy": round(total_equity_jpy, 2),
        "confidence": round(decision.confidence, 3),
        "stop_loss_jpy": "" if decision.stop_loss_jpy is None else round(decision.stop_loss_jpy, 2),
        "take_profit_jpy": "" if decision.take_profit_jpy is None else round(decision.take_profit_jpy, 2),
        "reason": decision.reason,
    }


def update_trailing_stop(
    state: dict[str, Any],
    bid_px: float,
    logger: logging.Logger,
) -> bool:
    """Ratchet stop_loss_jpy upward once unrealized profit exceeds TRAILING_ACTIVATE_PCT."""
    btc_amount = float(state.get("btc_amount", 0.0))
    avg_entry = float(state.get("avg_entry_price_jpy", 0.0))
    if btc_amount <= 1e-10 or avg_entry <= 0 or bid_px <= 0:
        return False

    prev_peak = float(state.get("peak_bid_jpy") or 0.0)
    peak_bid = max(prev_peak, bid_px)
    state_changed = peak_bid > prev_peak
    if state_changed:
        state["peak_bid_jpy"] = round(peak_bid, 2)

    gain_pct = ((peak_bid - avg_entry) / avg_entry) * 100.0
    if gain_pct >= config.TRAILING_ACTIVATE_PCT:
        # Guarantee stop-loss is above breakeven + round-trip fees (+0.30%), trailing peak by TRAILING_STOP_PCT
        floor_sl = avg_entry * 1.003
        trail_sl = peak_bid * (1.0 - config.TRAILING_STOP_PCT / 100.0)
        candidate_sl = round(max(floor_sl, trail_sl), 0)
        current_sl = state.get("last_stop_loss_jpy")
        if current_sl is None or candidate_sl > float(current_sl):
            state["last_stop_loss_jpy"] = candidate_sl
            save_state(state)
            logger.info(
                "Trailing SL raised | peak=%.0f (+%.2f%%) -> new SL=%.0f JPY (entry=%.0f)",
                peak_bid,
                gain_pct,
                candidate_sl,
                avg_entry,
            )
            return True

    if state_changed:
        save_state(state)
    return False


def check_stop_or_take_profit(
    state: dict[str, Any],
    price_jpy: float,
    logger: logging.Logger,
    bid_price_jpy: float | None = None,
) -> dict[str, Any] | None:
    """Update trailing stop and immediately execute SELL if bid price hits SL or TP."""
    btc_amount = float(state.get("btc_amount", 0.0))
    if btc_amount <= 1e-10:
        return None

    bid_px = bid_price_jpy if (bid_price_jpy is not None and bid_price_jpy > 0) else price_jpy
    update_trailing_stop(state, bid_px, logger)
    stop_loss = state.get("last_stop_loss_jpy")
    take_profit = state.get("last_take_profit_jpy")

    trigger_reason: str | None = None
    event_tag = "WATCH"
    if stop_loss is not None and bid_px <= float(stop_loss):
        trigger_reason = f"[自動損切り] 売気配({bid_px:.0f}円) <= 損切りライン({float(stop_loss):.0f}円)"
        event_tag = "AUTO_STOP_LOSS"
    elif take_profit is not None and bid_px >= float(take_profit):
        trigger_reason = f"[自動利確] 売気配({bid_px:.0f}円) >= 利確ライン({float(take_profit):.0f}円)"
        event_tag = "AUTO_TAKE_PROFIT"

    if trigger_reason is None:
        return None

    decision = TradeDecision(
        action="SELL",
        confidence=1.0,
        stop_loss_jpy=None,
        take_profit_jpy=None,
        reason=trigger_reason,
    )
    log_row = execute_decision(
        state=state,
        decision=decision,
        requested_action="SELL",
        price_jpy=price_jpy,
        fee_rate=config.FEE_RATE,
        bid_price_jpy=bid_px,
        slippage_rate=config.SLIPPAGE_RATE,
        bypass_min_hold=True,
    )
    save_state(state)
    append_trade_log(log_row)
    append_price_log(price_jpy, state, event=event_tag, bid_price_jpy=bid_px)

    logger.info(
        "%s executed | price=%.0f JPY | cash=%.2f JPY btc=%.8f equity=%.2f JPY | %s",
        event_tag,
        price_jpy,
        log_row["cash_jpy"],
        log_row["btc_amount"],
        log_row["total_equity_jpy"],
        trigger_reason,
    )
    return log_row


def run_cycle(
    logger: logging.Logger,
    mock_ai: bool = False,
    trigger_note: str = "SCHEDULED",
) -> dict[str, Any]:
    """Run one complete cycle: fetch data -> AI decision -> virtual execution -> persist."""
    state = load_state()
    snapshot = fetch_market_snapshot(pair=config.PAIR, candle_type=config.CANDLE_TYPE)
    ticker = snapshot["ticker"]
    price_jpy = float(ticker["last"])
    ask_price_jpy = float(ticker["sell"])
    bid_price_jpy = float(ticker["buy"])

    if mock_ai:
        decision, requested_action = decide_trade_mock(snapshot, state)
    else:
        is_alert = trigger_note.startswith("ALERT")
        selected_model = config.GEMINI_ALERT_MODEL if is_alert else config.GEMINI_ROUTINE_MODEL
        decision, requested_action = decide_trade(snapshot, state, model=selected_model)

        # Two-stage confirmation: escalate routine BUY/SELL proposals to premium model (gemini-4-hydrogen -> 3.6-flash)
        if (
            not is_alert
            and config.ENABLE_PREMIUM_CONFIRMATION
            and decision.action in ("BUY", "SELL")
            and selected_model != config.GEMINI_ALERT_MODEL
        ):
            logger.info(
                "Routine model proposed %s -> escalating to %s for final confirmation...",
                decision.action,
                config.GEMINI_ALERT_MODEL,
            )
            try:
                confirmed_decision, confirmed_req = decide_trade(
                    snapshot,
                    state,
                    model=config.GEMINI_ALERT_MODEL,
                )
                decision = confirmed_decision.model_copy(
                    update={"reason": f"[2段階審査] {confirmed_decision.reason}"}
                )
                requested_action = confirmed_req
            except Exception as exc:
                logger.warning("Premium confirmation failed (%s); keeping routine decision.", exc)

    log_row = execute_decision(
        state=state,
        decision=decision,
        requested_action=requested_action,
        price_jpy=price_jpy,
        fee_rate=config.FEE_RATE,
        ask_price_jpy=ask_price_jpy,
        bid_price_jpy=bid_price_jpy,
        slippage_rate=config.SLIPPAGE_RATE,
    )

    save_state(state)
    append_trade_log(log_row)
    append_price_log(price_jpy, state, event=f"AI_{log_row['action']}_{trigger_note}", bid_price_jpy=bid_price_jpy)

    logger.info(
        "Cycle done (%s) | pair=%s price=%.0f JPY | action=%s (req=%s, conf=%.2f) | "
        "cash=%.2f JPY btc=%.8f equity=%.2f JPY | reason=%s",
        trigger_note,
        config.PAIR,
        price_jpy,
        log_row["action"],
        log_row["requested_action"],
        decision.confidence,
        log_row["cash_jpy"],
        log_row["btc_amount"],
        log_row["total_equity_jpy"],
        decision.reason,
    )
    return log_row


def run_watch_loop(
    logger: logging.Logger,
    watch_interval: int,
    ai_interval: int,
    max_seconds: float | None,
    trigger_pct: float,
    mock_ai: bool = False,
) -> None:
    """Watch BTC/JPY price frequently while executing auto SL/TP and AI trades."""
    start_monotonic = time.monotonic()
    last_ai_monotonic = -1e9
    last_ai_price: float | None = None

    logger.info(
        "Starting watch-and-trade mode | pair=%s watch=%ds ai_interval=%ds trigger_pct=%.2f%% max_sec=%s mock_ai=%s",
        config.PAIR,
        watch_interval,
        ai_interval,
        trigger_pct,
        f"{max_seconds:.0f}" if max_seconds is not None else "infinite",
        mock_ai,
    )

    try:
        while True:
            tick_start = time.monotonic()
            try:
                now_mono = time.monotonic()
                time_for_ai = (now_mono - last_ai_monotonic) >= ai_interval

                if time_for_ai or last_ai_price is None:
                    row = run_cycle(logger, mock_ai=mock_ai, trigger_note="PERIODIC")
                    last_ai_monotonic = time.monotonic()
                    last_ai_price = float(row["price_jpy"])
                else:
                    ticker = fetch_ticker(pair=config.PAIR)
                    price_jpy = float(ticker["last"])
                    bid_price_jpy = float(ticker["buy"])
                    state = load_state()

                    # 1) Immediate stop-loss / take-profit execution (using real bid price)
                    auto_row = check_stop_or_take_profit(state, price_jpy, logger, bid_price_jpy=bid_price_jpy)
                    if auto_row is not None:
                        last_ai_price = price_jpy
                    else:
                        move_pct = (
                            ((price_jpy - last_ai_price) / last_ai_price) * 100.0
                            if last_ai_price > 0
                            else 0.0
                        )
                        # 2) Sudden price move trigger -> wake up Gemini immediately
                        if abs(move_pct) >= trigger_pct:
                            logger.info(
                                "Price alert! move=%+.2f%% (threshold %.2f%%) -> triggering AI decision...",
                                move_pct,
                                trigger_pct,
                            )
                            row = run_cycle(
                                logger,
                                mock_ai=mock_ai,
                                trigger_note=f"ALERT_{move_pct:+.2f}PCT",
                            )
                            last_ai_monotonic = time.monotonic()
                            last_ai_price = float(row["price_jpy"])
                        else:
                            append_price_log(price_jpy, state, event="WATCH", bid_price_jpy=bid_price_jpy)
                            equity = float(state["cash_jpy"]) + float(state["btc_amount"]) * bid_price_jpy
                            logger.info(
                                "Watch | last=%.0f bid=%.0f JPY (diff=%+.2f%%) | cash=%.2f btc=%.8f equity=%.2f JPY",
                                price_jpy,
                                bid_price_jpy,
                                move_pct,
                                float(state["cash_jpy"]),
                                float(state["btc_amount"]),
                                equity,
                            )
            except Exception as exc:
                logger.exception("Watch tick error caught (loop will continue): %s", exc)

            elapsed_total = time.monotonic() - start_monotonic
            if max_seconds is not None and elapsed_total >= max_seconds:
                logger.info("Watch duration reached (%.1fs). Stopping cleanly.", elapsed_total)
                break

            tick_elapsed = time.monotonic() - tick_start
            sleep_seconds = max(1.0, watch_interval - tick_elapsed)
            if max_seconds is not None:
                remaining = max_seconds - elapsed_total
                if remaining <= 0:
                    break
                sleep_seconds = min(sleep_seconds, remaining)

            time.sleep(sleep_seconds)
    except KeyboardInterrupt:
        logger.info("Watch loop interrupted by user (KeyboardInterrupt). State saved safely.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="bitbank + Gemini API 24-hour BTC/JPY paper trading simulator"
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="Run a single simulation cycle and exit.",
    )
    parser.add_argument(
        "--watch",
        action="store_true",
        help="Continuously watch price (auto SL/TP + sudden move AI trigger) while trading.",
    )
    parser.add_argument(
        "--watch-interval",
        type=int,
        default=config.WATCH_INTERVAL_SECONDS,
        help=f"Price watch interval in seconds in --watch mode (default: {config.WATCH_INTERVAL_SECONDS}).",
    )
    parser.add_argument(
        "--trigger-pct",
        type=float,
        default=config.PRICE_TRIGGER_PCT,
        help=f"Price move %% threshold to trigger Gemini early in --watch mode (default: {config.PRICE_TRIGGER_PCT}).",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=config.POLL_INTERVAL_SECONDS,
        help=f"AI decision polling interval in seconds (default: {config.POLL_INTERVAL_SECONDS}).",
    )
    parser.add_argument(
        "--duration-hours",
        type=float,
        default=config.DEFAULT_RUN_HOURS,
        help=f"Total run duration in hours; 0 for infinite (default: {config.DEFAULT_RUN_HOURS}).",
    )
    parser.add_argument(
        "--duration-minutes",
        type=float,
        default=None,
        help="Optional run duration in minutes (overrides --duration-hours; useful for CI/Actions).",
    )
    parser.add_argument(
        "--mock-ai",
        action="store_true",
        help="Use deterministic mock decider instead of calling Gemini API (for local testing).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    logger = setup_logging()

    if args.once:
        logger.info("Starting single-cycle test (--once, mock_ai=%s)...", args.mock_ai)
        try:
            run_cycle(logger, mock_ai=args.mock_ai, trigger_note="ONCE")
            return 0
        except Exception as exc:
            logger.exception("Single cycle failed: %s", exc)
            return 1

    if args.duration_minutes is not None:
        max_seconds: float | None = args.duration_minutes * 60.0 if args.duration_minutes > 0 else None
    else:
        max_seconds = args.duration_hours * 3600.0 if args.duration_hours > 0 else None

    if args.watch:
        if not args.mock_ai and not config.GEMINI_API_KEY:
            logger.error(
                "GEMINI_API_KEY が設定されていません。GitHub の Repository secrets に "
                "GEMINI_API_KEY を登録するか、ローカルの .env に設定してください。"
            )
            return 1
        run_watch_loop(
            logger=logger,
            watch_interval=args.watch_interval,
            ai_interval=args.interval,
            max_seconds=max_seconds,
            trigger_pct=args.trigger_pct,
            mock_ai=args.mock_ai,
        )
        return 0

    start_monotonic = time.monotonic()
    logger.info(
        "Starting continuous simulation | pair=%s interval=%ds max_sec=%s mock_ai=%s",
        config.PAIR,
        args.interval,
        f"{max_seconds:.0f}" if max_seconds is not None else "infinite",
        args.mock_ai,
    )

    try:
        while True:
            cycle_start = time.monotonic()
            try:
                run_cycle(logger, mock_ai=args.mock_ai, trigger_note="LOOP")
            except Exception as exc:
                logger.exception("Cycle error caught (loop will continue): %s", exc)

            elapsed_total = time.monotonic() - start_monotonic
            if max_seconds is not None and elapsed_total >= max_seconds:
                logger.info("Target duration reached. Stopping simulator.")
                break

            cycle_elapsed = time.monotonic() - cycle_start
            sleep_seconds = max(1.0, args.interval - cycle_elapsed)
            if max_seconds is not None:
                remaining = max_seconds - elapsed_total
                if remaining <= 0:
                    break
                sleep_seconds = min(sleep_seconds, remaining)

            logger.info("Sleeping %.1f seconds until next cycle...", sleep_seconds)
            time.sleep(sleep_seconds)
    except KeyboardInterrupt:
        logger.info("Simulator interrupted by user (KeyboardInterrupt). State saved safely.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
