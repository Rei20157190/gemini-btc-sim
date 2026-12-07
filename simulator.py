"""24-hour BTC/JPY paper trading simulator using bitbank public API and Gemini API."""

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
from market_data import fetch_market_snapshot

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
    "reason",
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


def execute_decision(
    state: dict[str, Any],
    decision: TradeDecision,
    requested_action: str,
    price_jpy: float,
    fee_rate: float = config.FEE_RATE,
) -> dict[str, Any]:
    """Execute BUY / SELL / HOLD in spot simulation without negative balances."""
    cash_jpy = max(0.0, float(state["cash_jpy"]))
    btc_amount = max(0.0, float(state["btc_amount"]))
    avg_entry = max(0.0, float(state["avg_entry_price_jpy"]))

    executed_action = decision.action
    btc_qty = 0.0
    fee_jpy = 0.0

    if executed_action == "BUY" and cash_jpy >= config.MIN_TRADE_JPY and price_jpy > 0:
        spend_jpy = cash_jpy
        fee_jpy = spend_jpy * fee_rate
        net_jpy = max(0.0, spend_jpy - fee_jpy)
        btc_qty = net_jpy / price_jpy

        total_cost = btc_amount * avg_entry + spend_jpy
        new_btc_amount = btc_amount + btc_qty
        avg_entry = total_cost / new_btc_amount if new_btc_amount > 0 else 0.0

        btc_amount = new_btc_amount
        cash_jpy = 0.0
        state["last_stop_loss_jpy"] = decision.stop_loss_jpy

    elif executed_action == "SELL" and btc_amount > 1e-10 and price_jpy > 0:
        btc_qty = btc_amount
        gross_jpy = btc_qty * price_jpy
        fee_jpy = gross_jpy * fee_rate
        net_jpy = max(0.0, gross_jpy - fee_jpy)

        cash_jpy += net_jpy
        btc_amount = 0.0
        avg_entry = 0.0
        state["last_stop_loss_jpy"] = None

    else:
        executed_action = "HOLD"
        if btc_amount > 1e-10 and decision.stop_loss_jpy is not None:
            state["last_stop_loss_jpy"] = decision.stop_loss_jpy

    # Enforce strict non-negative invariants
    state["cash_jpy"] = round(max(0.0, cash_jpy), 4)
    state["btc_amount"] = round(max(0.0, btc_amount), 8)
    state["avg_entry_price_jpy"] = round(max(0.0, avg_entry), 2)

    total_equity_jpy = state["cash_jpy"] + state["btc_amount"] * price_jpy

    return {
        "timestamp": datetime.now(JST).isoformat(),
        "action": executed_action,
        "requested_action": requested_action,
        "price_jpy": round(price_jpy, 2),
        "btc_qty": round(btc_qty, 8),
        "fee_jpy": round(fee_jpy, 4),
        "cash_jpy": round(state["cash_jpy"], 2),
        "btc_amount": round(state["btc_amount"], 8),
        "total_equity_jpy": round(total_equity_jpy, 2),
        "confidence": round(decision.confidence, 3),
        "stop_loss_jpy": "" if decision.stop_loss_jpy is None else round(decision.stop_loss_jpy, 2),
        "reason": decision.reason,
    }


def run_cycle(logger: logging.Logger, mock_ai: bool = False) -> dict[str, Any]:
    """Run one complete cycle: fetch data -> AI decision -> virtual execution -> persist."""
    state = load_state()
    snapshot = fetch_market_snapshot(pair=config.PAIR, candle_type=config.CANDLE_TYPE)
    price_jpy = float(snapshot["ticker"]["last"])

    if mock_ai:
        decision, requested_action = decide_trade_mock(snapshot, state)
    else:
        decision, requested_action = decide_trade(snapshot, state)

    log_row = execute_decision(
        state=state,
        decision=decision,
        requested_action=requested_action,
        price_jpy=price_jpy,
        fee_rate=config.FEE_RATE,
    )

    save_state(state)
    append_trade_log(log_row)

    logger.info(
        "Cycle done | pair=%s price=%.0f JPY | action=%s (req=%s, conf=%.2f) | "
        "cash=%.2f JPY btc=%.8f equity=%.2f JPY | reason=%s",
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
        "--interval",
        type=int,
        default=config.POLL_INTERVAL_SECONDS,
        help=f"Polling interval in seconds (default: {config.POLL_INTERVAL_SECONDS}).",
    )
    parser.add_argument(
        "--duration-hours",
        type=float,
        default=config.DEFAULT_RUN_HOURS,
        help=f"Total run duration in hours; 0 for infinite (default: {config.DEFAULT_RUN_HOURS}).",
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
            run_cycle(logger, mock_ai=args.mock_ai)
            return 0
        except Exception as exc:
            logger.exception("Single cycle failed: %s", exc)
            return 1

    start_monotonic = time.monotonic()
    max_seconds = args.duration_hours * 3600.0 if args.duration_hours > 0 else None
    logger.info(
        "Starting continuous simulation | pair=%s interval=%ds duration_hours=%s mock_ai=%s",
        config.PAIR,
        args.interval,
        args.duration_hours if args.duration_hours > 0 else "infinite",
        args.mock_ai,
    )

    try:
        while True:
            cycle_start = time.monotonic()
            try:
                run_cycle(logger, mock_ai=args.mock_ai)
            except Exception as exc:
                logger.exception("Cycle error caught (loop will continue): %s", exc)

            elapsed_total = time.monotonic() - start_monotonic
            if max_seconds is not None and elapsed_total >= max_seconds:
                logger.info("Target duration (%.2f hours) reached. Stopping simulator.", args.duration_hours)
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
