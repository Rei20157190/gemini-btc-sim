"""Configuration settings for the bitbank + Gemini crypto trading simulator."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

# Load .env from project root if present (does not overwrite existing OS env vars)
load_dotenv(BASE_DIR / ".env")

# Simulation parameters
INITIAL_BALANCE_JPY: float = float(os.getenv("INITIAL_BALANCE_JPY", "50000"))
POLL_INTERVAL_SECONDS: int = int(os.getenv("POLL_INTERVAL_SECONDS", "300"))
WATCH_INTERVAL_SECONDS: int = int(os.getenv("WATCH_INTERVAL_SECONDS", "10"))
PRICE_TRIGGER_PCT: float = float(os.getenv("PRICE_TRIGGER_PCT", "0.35"))
REENTRY_COOLDOWN_SECONDS: int = int(os.getenv("REENTRY_COOLDOWN_SECONDS", "3600"))
MIN_HOLD_SECONDS: int = int(os.getenv("MIN_HOLD_SECONDS", "1800"))
TRAILING_ACTIVATE_PCT: float = float(os.getenv("TRAILING_ACTIVATE_PCT", "0.8"))
TRAILING_STOP_PCT: float = float(os.getenv("TRAILING_STOP_PCT", "0.6"))
FEE_RATE: float = float(os.getenv("FEE_RATE", "0.0012"))  # bitbank Taker 0.12%
SLIPPAGE_RATE: float = float(os.getenv("SLIPPAGE_RATE", "0.0002"))  # 0.02% slippage
MIN_TRADE_JPY: float = float(os.getenv("MIN_TRADE_JPY", "100"))
DEFAULT_RUN_HOURS: float = float(os.getenv("DEFAULT_RUN_HOURS", "24"))

# bitbank public API settings
BITBANK_BASE_URL: str = "https://public.bitbank.cc"
PAIR: str = os.getenv("TRADING_PAIR", "btc_jpy")
CANDLE_TYPE: str = os.getenv("CANDLE_TYPE", "15min")
HTTP_TIMEOUT_SECONDS: int = int(os.getenv("HTTP_TIMEOUT_SECONDS", "15"))

# Gemini API settings (never hardcode API keys)
GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")
GEMINI_ROUTINE_MODEL: str = os.getenv("GEMINI_ROUTINE_MODEL", "gemini-3.5-flash-lite")
GEMINI_ENSEMBLE_MODELS: list[str] = [
    m.strip()
    for m in os.getenv(
        "GEMINI_ENSEMBLE_MODELS",
        "gemini-4-hydrogen,gemini-3.6-flash,gemini-3.5-flash-lite",
    ).split(",")
    if m.strip()
]
GEMINI_ENSEMBLE_MIN_VOTES: int = int(os.getenv("GEMINI_ENSEMBLE_MIN_VOTES", "2"))
GEMINI_FALLBACK_MODELS: list[str] = [
    m.strip()
    for m in os.getenv(
        "GEMINI_FALLBACK_MODELS",
        "gemini-3.6-flash,gemini-3.5-flash,gemini-3.5-flash-lite",
    ).split(",")
    if m.strip()
]

# Persistence paths
STATE_FILE: Path = BASE_DIR / "state.json"
TRADES_CSV_FILE: Path = BASE_DIR / "trades.csv"
PRICE_LOG_CSV_FILE: Path = BASE_DIR / "price_log.csv"
LOG_FILE: Path = BASE_DIR / "simulator.log"
