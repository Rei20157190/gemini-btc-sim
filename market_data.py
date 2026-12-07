"""Market data fetcher and technical indicator calculator for bitbank public API."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

import requests

import config

INTRADAY_CANDLE_TYPES = {"1min", "5min", "15min", "30min", "1hour"}


class MarketDataError(RuntimeError):
    """Raised when fetching or parsing market data fails."""


def _get_json(url: str, timeout: int = config.HTTP_TIMEOUT_SECONDS) -> dict[str, Any]:
    try:
        resp = requests.get(url, timeout=timeout)
        resp.raise_for_status()
        payload = resp.json()
    except requests.RequestException as exc:
        raise MarketDataError(f"HTTP request failed for {url}: {exc}") from exc
    except ValueError as exc:
        raise MarketDataError(f"Invalid JSON returned from {url}: {exc}") from exc

    if payload.get("success") != 1 or "data" not in payload:
        raise MarketDataError(f"Unexpected bitbank API response from {url}: {payload}")
    return payload["data"]


def fetch_ticker(pair: str = config.PAIR) -> dict[str, Any]:
    """Fetch current ticker from bitbank public API."""
    url = f"{config.BITBANK_BASE_URL}/{pair}/ticker"
    data = _get_json(url)
    return {
        "pair": pair,
        "sell": float(data["sell"]),
        "buy": float(data["buy"]),
        "high": float(data["high"]),
        "low": float(data["low"]),
        "last": float(data["last"]),
        "vol": float(data["vol"]),
        "timestamp": int(data["timestamp"]),
    }


def _fetch_candlestick_raw(pair: str, candle_type: str, date_key: str) -> list[dict[str, Any]]:
    url = f"{config.BITBANK_BASE_URL}/{pair}/candlestick/{candle_type}/{date_key}"
    data = _get_json(url)
    candlesticks = data.get("candlestick", [])
    if not candlesticks:
        return []
    ohlcv_rows = candlesticks[0].get("ohlcv", [])
    parsed: list[dict[str, Any]] = []
    for row in ohlcv_rows:
        if len(row) < 6:
            continue
        parsed.append(
            {
                "open": float(row[0]),
                "high": float(row[1]),
                "low": float(row[2]),
                "close": float(row[3]),
                "volume": float(row[4]),
                "timestamp": int(row[5]),
            }
        )
    return parsed


def fetch_candlesticks(
    pair: str = config.PAIR,
    candle_type: str = config.CANDLE_TYPE,
) -> list[dict[str, Any]]:
    """Fetch recent OHLCV candles from bitbank (UTC date keys).

    For intraday candles, fetches both yesterday and today (UTC) so indicators
    have enough history even right after 00:00 UTC.
    """
    now_utc = datetime.now(timezone.utc)
    if candle_type in INTRADAY_CANDLE_TYPES:
        date_keys = [
            (now_utc - timedelta(days=1)).strftime("%Y%m%d"),
            now_utc.strftime("%Y%m%d"),
        ]
    else:
        date_keys = [str(now_utc.year - 1), str(now_utc.year)]

    candles_by_ts: dict[int, dict[str, Any]] = {}
    errors: list[str] = []
    for key in date_keys:
        try:
            for item in _fetch_candlestick_raw(pair, candle_type, key):
                candles_by_ts[item["timestamp"]] = item
        except MarketDataError as exc:
            errors.append(str(exc))

    if not candles_by_ts:
        raise MarketDataError(f"Failed to fetch candlesticks for {pair}/{candle_type}: {'; '.join(errors)}")

    return [candles_by_ts[ts] for ts in sorted(candles_by_ts.keys())]


def calculate_sma(closes: list[float], period: int) -> float | None:
    """Calculate Simple Moving Average for the given period."""
    if len(closes) < period or period <= 0:
        return None
    return round(sum(closes[-period:]) / period, 2)


def calculate_rsi(closes: list[float], period: int = 14) -> float | None:
    """Calculate Wilder's Relative Strength Index (RSI)."""
    if len(closes) < period + 1 or period <= 0:
        return None

    deltas = [closes[i] - closes[i - 1] for i in range(1, len(closes))]
    gains = [max(d, 0.0) for d in deltas]
    losses = [max(-d, 0.0) for d in deltas]

    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period

    for i in range(period, len(deltas)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period

    if avg_loss == 0:
        return 100.0
    rs = avg_gain / avg_loss
    return round(100.0 - (100.0 / (1.0 + rs)), 2)


def fetch_market_snapshot(
    pair: str = config.PAIR,
    candle_type: str = config.CANDLE_TYPE,
) -> dict[str, Any]:
    """Fetch ticker + candlesticks and compute summary technical indicators."""
    ticker = fetch_ticker(pair=pair)
    candles = fetch_candlesticks(pair=pair, candle_type=candle_type)
    closes = [c["close"] for c in candles]

    sma_5 = calculate_sma(closes, 5)
    sma_20 = calculate_sma(closes, 20)
    rsi_14 = calculate_rsi(closes, 14)

    recent_change_pct: float | None = None
    if len(closes) >= 2 and closes[-2] > 0:
        recent_change_pct = round(((closes[-1] - closes[-2]) / closes[-2]) * 100.0, 4)

    change_4_candles_pct: float | None = None
    if len(closes) >= 5 and closes[-5] > 0:
        change_4_candles_pct = round(((closes[-1] - closes[-5]) / closes[-5]) * 100.0, 4)

    recent_candles = [
        {
            "time_utc": datetime.fromtimestamp(c["timestamp"] / 1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M"),
            "open": c["open"],
            "high": c["high"],
            "low": c["low"],
            "close": c["close"],
            "volume": round(c["volume"], 6),
        }
        for c in candles[-8:]
    ]

    return {
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        "pair": pair,
        "candle_type": candle_type,
        "ticker": ticker,
        "indicators": {
            "candle_count": len(candles),
            "sma_5": sma_5,
            "sma_20": sma_20,
            "rsi_14": rsi_14,
            "recent_candle_change_pct": recent_change_pct,
            "change_4_candles_pct": change_4_candles_pct,
        },
        "recent_candles": recent_candles,
    }


if __name__ == "__main__":
    import json

    snapshot = fetch_market_snapshot()
    print(json.dumps(snapshot, ensure_ascii=False, indent=2))
