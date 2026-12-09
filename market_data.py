"""Market data fetcher, multi-timeframe technical indicators, and crypto news reader."""

from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from typing import Any

import requests

import config

INTRADAY_CANDLE_TYPES = {"1min", "5min", "15min", "30min", "1hour"}

NEWS_RSS_URLS = [
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://cointelegraph.com/rss/tag/bitcoin",
]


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
    days_back: int = 1,
) -> list[dict[str, Any]]:
    """Fetch recent OHLCV candles from bitbank (UTC date keys)."""
    now_utc = datetime.now(timezone.utc)
    if candle_type in INTRADAY_CANDLE_TYPES:
        date_keys = [
            (now_utc - timedelta(days=d)).strftime("%Y%m%d")
            for d in range(days_back, -1, -1)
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
    if len(closes) < period or period <= 0:
        return None
    return round(sum(closes[-period:]) / period, 2)


def _ema_series(values: list[float], period: int) -> list[float]:
    if len(values) < period or period <= 0:
        return []
    k = 2.0 / (period + 1)
    ema = sum(values[:period]) / period
    series = [ema]
    for v in values[period:]:
        ema = v * k + ema * (1.0 - k)
        series.append(ema)
    return series


def calculate_rsi(closes: list[float], period: int = 14) -> float | None:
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


def calculate_macd(
    closes: list[float],
    fast: int = 12,
    slow: int = 26,
    signal_period: int = 9,
) -> dict[str, float] | None:
    if len(closes) < slow + signal_period:
        return None
    ema_fast = _ema_series(closes, fast)
    ema_slow = _ema_series(closes, slow)
    offset = slow - fast
    macd_line = [ema_fast[i + offset] - ema_slow[i] for i in range(len(ema_slow))]
    signal_line = _ema_series(macd_line, signal_period)
    if not signal_line:
        return None
    macd_val = macd_line[-1]
    sig_val = signal_line[-1]
    hist_val = macd_val - sig_val
    return {
        "macd": round(macd_val, 2),
        "signal": round(sig_val, 2),
        "histogram": round(hist_val, 2),
    }


def calculate_bollinger_bands(
    closes: list[float],
    period: int = 20,
    num_std: float = 2.0,
) -> dict[str, float] | None:
    if len(closes) < period:
        return None
    window = closes[-period:]
    mid = sum(window) / period
    variance = sum((x - mid) ** 2 for x in window) / period
    std = math.sqrt(variance)
    upper = mid + num_std * std
    lower = mid - num_std * std
    band_width = upper - lower
    pos_pct = ((closes[-1] - lower) / band_width * 100.0) if band_width > 0 else 50.0
    return {
        "upper": round(upper, 2),
        "middle": round(mid, 2),
        "lower": round(lower, 2),
        "position_pct": round(pos_pct, 1),
    }


def calculate_atr(candles: list[dict[str, Any]], period: int = 14) -> dict[str, float] | None:
    if len(candles) < period + 1:
        return None
    trs: list[float] = []
    for i in range(1, len(candles)):
        high = candles[i]["high"]
        low = candles[i]["low"]
        prev_close = candles[i - 1]["close"]
        tr = max(high - low, abs(high - prev_close), abs(low - prev_close))
        trs.append(tr)
    atr = sum(trs[:period]) / period
    for tr in trs[period:]:
        atr = (atr * (period - 1) + tr) / period
    last_close = candles[-1]["close"]
    atr_pct = (atr / last_close * 100.0) if last_close > 0 else 0.0
    return {
        "atr_jpy": round(atr, 2),
        "atr_pct": round(atr_pct, 3),
    }


def fetch_higher_timeframe_summary(pair: str = config.PAIR) -> dict[str, Any] | None:
    """Fetch 1-hour candlesticks to determine the broader market trend."""
    try:
        candles_1h = fetch_candlesticks(pair=pair, candle_type="1hour", days_back=2)
    except MarketDataError:
        return None

    closes = [c["close"] for c in candles_1h]
    sma_5 = calculate_sma(closes, 5)
    sma_20 = calculate_sma(closes, 20)
    rsi_14 = calculate_rsi(closes, 14)
    macd = calculate_macd(closes)

    trend = "SIDEWAYS"
    if sma_5 is not None and sma_20 is not None:
        diff_pct = (sma_5 - sma_20) / sma_20 * 100.0 if sma_20 > 0 else 0.0
        if diff_pct >= 0.15:
            trend = "UPTREND"
        elif diff_pct <= -0.15:
            trend = "DOWNTREND"

    return {
        "candle_type": "1hour",
        "trend": trend,
        "sma_5": sma_5,
        "sma_20": sma_20,
        "rsi_14": rsi_14,
        "macd_histogram": macd["histogram"] if macd else None,
    }


def fetch_crypto_news_headlines(limit: int = 5) -> list[dict[str, str]]:
    """Fetch latest BTC/crypto news headlines from public RSS feeds (best-effort)."""
    headlines: list[dict[str, str]] = []
    seen_titles: set[str] = set()

    for url in NEWS_RSS_URLS:
        if len(headlines) >= limit:
            break
        try:
            resp = requests.get(
                url,
                timeout=5,
                headers={"User-Agent": "crypto-sim-bot/1.0"},
            )
            if resp.status_code != 200:
                continue
            root = ET.fromstring(resp.content)
            for item in root.findall(".//item"):
                title = (item.findtext("title") or "").strip()
                pub_date = (item.findtext("pubDate") or "").strip()
                if not title or title in seen_titles:
                    continue
                seen_titles.add(title)
                headlines.append({"title": title[:140], "published": pub_date[:25]})
                if len(headlines) >= limit:
                    break
        except Exception:
            continue

    return headlines


def fetch_market_snapshot(
    pair: str = config.PAIR,
    candle_type: str = config.CANDLE_TYPE,
) -> dict[str, Any]:
    """Fetch ticker + multi-timeframe candlesticks + indicators + latest crypto news."""
    ticker = fetch_ticker(pair=pair)
    candles = fetch_candlesticks(pair=pair, candle_type=candle_type)
    closes = [c["close"] for c in candles]
    volumes = [c["volume"] for c in candles]

    sma_5 = calculate_sma(closes, 5)
    sma_20 = calculate_sma(closes, 20)
    rsi_14 = calculate_rsi(closes, 14)
    macd = calculate_macd(closes)
    bb = calculate_bollinger_bands(closes, 20, 2.0)
    atr = calculate_atr(candles, 14)

    volume_ratio_20: float | None = None
    if len(volumes) >= 20:
        avg_vol = sum(volumes[-20:]) / 20.0
        if avg_vol > 0:
            volume_ratio_20 = round(volumes[-1] / avg_vol, 2)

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

    higher_tf = fetch_higher_timeframe_summary(pair=pair)
    news_headlines = fetch_crypto_news_headlines(limit=5)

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
            "macd": macd,
            "bollinger_20": bb,
            "atr_14": atr,
            "volume_ratio_20": volume_ratio_20,
            "recent_candle_change_pct": recent_change_pct,
            "change_4_candles_pct": change_4_candles_pct,
        },
        "higher_timeframe": higher_tf,
        "recent_candles": recent_candles,
        "news_headlines": news_headlines,
    }


if __name__ == "__main__":
    import json

    snapshot = fetch_market_snapshot()
    print(json.dumps(snapshot, ensure_ascii=False, indent=2))
