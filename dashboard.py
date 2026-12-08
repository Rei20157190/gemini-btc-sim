"""Generate equity/price chart (chart.png), update README.md dashboard, and write GitHub Step Summary."""

from __future__ import annotations

import csv
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

import config

JST = timezone(timedelta(hours=9))
CHART_FILE = config.BASE_DIR / "chart.png"
README_FILE = config.BASE_DIR / "README.md"

START_MARKER = "<!-- DASHBOARD:START -->"
END_MARKER = "<!-- DASHBOARD:END -->"


def _parse_iso(ts: str) -> datetime | None:
    try:
        dt = datetime.fromisoformat(ts)
        if dt.tzinfo is None:
            return dt.replace(tzinfo=JST)
        return dt.astimezone(JST)
    except Exception:
        return None


def _to_float(val: Any, default: float = 0.0) -> float:
    try:
        if val is None or val == "":
            return default
        return float(val)
    except Exception:
        return default


def load_state() -> dict[str, Any]:
    if not config.STATE_FILE.exists():
        return {
            "cash_jpy": config.INITIAL_BALANCE_JPY,
            "btc_amount": 0.0,
            "avg_entry_price_jpy": 0.0,
            "last_stop_loss_jpy": None,
            "last_take_profit_jpy": None,
            "updated_at": datetime.now(JST).isoformat(),
        }
    with config.STATE_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def load_trades() -> list[dict[str, Any]]:
    if not config.TRADES_CSV_FILE.exists():
        return []
    rows: list[dict[str, Any]] = []
    with config.TRADES_CSV_FILE.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for raw in reader:
            # Handle legacy 12-column rows gracefully if any extra field spilled into None
            extra = raw.get(None)
            if extra and "take_profit_jpy" not in raw:
                raw["reason"] = extra[-1]
            rows.append(raw)
    return rows


def load_price_log() -> list[dict[str, Any]]:
    if not config.PRICE_LOG_CSV_FILE.exists():
        return []
    with config.PRICE_LOG_CSV_FILE.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def generate_chart(
    state: dict[str, Any],
    trades: list[dict[str, Any]],
    price_rows: list[dict[str, Any]],
) -> bool:
    """Render BTC/JPY price + Total Equity chart to chart.png."""
    times: list[datetime] = []
    prices: list[float] = []
    equities: list[float] = []

    source = price_rows if price_rows else trades
    for r in source:
        dt = _parse_iso(r.get("timestamp", ""))
        px = _to_float(r.get("price_jpy"))
        eq = _to_float(r.get("total_equity_jpy"), config.INITIAL_BALANCE_JPY)
        if dt is not None and px > 0:
            times.append(dt)
            prices.append(px)
            equities.append(eq)

    if not times:
        return False

    plt.style.use("dark_background")
    fig, (ax1, ax2) = plt.subplots(
        2,
        1,
        figsize=(10, 6.4),
        sharex=True,
        gridspec_kw={"height_ratios": [1.2, 1.0]},
    )
    fig.patch.set_facecolor("#0d1117")
    for ax in (ax1, ax2):
        ax.set_facecolor("#161b22")
        ax.grid(True, color="#30363d", linestyle="--", linewidth=0.6, alpha=0.8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#30363d")
        ax.spines["bottom"].set_color("#30363d")

    # Top: BTC/JPY price
    ax1.plot(times, prices, color="#58a6ff", linewidth=1.8, label="BTC/JPY Price")
    ax1.set_title("BTC/JPY Paper Trading Simulator (bitbank + Gemini)", fontsize=12, fontweight="bold", pad=10, color="#f0f6fc")
    ax1.set_ylabel("BTC/JPY (JPY)", color="#c9d1d9")
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))

    buy_x, buy_y, sell_x, sell_y = [], [], [], []
    for t in trades:
        dt = _parse_iso(t.get("timestamp", ""))
        px = _to_float(t.get("price_jpy"))
        act = (t.get("action") or "").upper()
        if dt is not None and px > 0:
            if act == "BUY":
                buy_x.append(dt)
                buy_y.append(px)
            elif act == "SELL":
                sell_x.append(dt)
                sell_y.append(px)

    if buy_x:
        ax1.scatter(buy_x, buy_y, marker="^", s=90, color="#3fb950", zorder=5, label="BUY")
    if sell_x:
        ax1.scatter(sell_x, sell_y, marker="v", s=90, color="#f85149", zorder=5, label="SELL")

    if _to_float(state.get("btc_amount")) > 1e-10:
        sl = state.get("last_stop_loss_jpy")
        tp = state.get("last_take_profit_jpy")
        if sl is not None:
            ax1.axhline(float(sl), color="#f85149", linestyle=":", linewidth=1.2, label=f"Stop Loss ({float(sl):,.0f})")
        if tp is not None:
            ax1.axhline(float(tp), color="#3fb950", linestyle=":", linewidth=1.2, label=f"Take Profit ({float(tp):,.0f})")

    ax1.legend(loc="upper left", frameon=True, facecolor="#0d1117", edgecolor="#30363d", fontsize=8.5)

    # Bottom: Total Equity
    ax2.plot(times, equities, color="#d2a8ff", linewidth=2.0, label="Total Equity (JPY)")
    ax2.axhline(config.INITIAL_BALANCE_JPY, color="#8b949e", linestyle="--", linewidth=1.0, label=f"Initial ({config.INITIAL_BALANCE_JPY:,.0f} JPY)")
    ax2.set_ylabel("Equity (JPY)", color="#c9d1d9")
    ax2.set_xlabel("Time (JST)", color="#c9d1d9")
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))

    eq_min, eq_max = min(equities + [config.INITIAL_BALANCE_JPY]), max(equities + [config.INITIAL_BALANCE_JPY])
    pad = max(50.0, (eq_max - eq_min) * 0.25)
    ax2.set_ylim(eq_min - pad, eq_max + pad)
    ax2.legend(loc="upper left", frameon=True, facecolor="#0d1117", edgecolor="#30363d", fontsize=8.5)

    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%m/%d %H:%M", tz=JST))
    fig.autofmt_xdate(rotation=25)
    fig.tight_layout()
    fig.savefig(CHART_FILE, dpi=140, facecolor=fig.get_facecolor())
    plt.close(fig)
    return True


def _action_badge(action: str) -> str:
    act = (action or "").upper()
    if act == "BUY":
        return "🟢 BUY"
    if act == "SELL":
        return "🔴 SELL"
    return "⚪ HOLD"


def build_dashboard_markdown(
    state: dict[str, Any],
    trades: list[dict[str, Any]],
    price_rows: list[dict[str, Any]],
    has_chart: bool,
    include_chart_image: bool = True,
) -> str:
    cash = _to_float(state.get("cash_jpy"), config.INITIAL_BALANCE_JPY)
    btc = _to_float(state.get("btc_amount"), 0.0)
    avg_entry = _to_float(state.get("avg_entry_price_jpy"), 0.0)
    sl = state.get("last_stop_loss_jpy")
    tp = state.get("last_take_profit_jpy")

    latest_price = 0.0
    latest_equity = cash
    if price_rows:
        latest_price = _to_float(price_rows[-1].get("price_jpy"))
        latest_equity = _to_float(price_rows[-1].get("total_equity_jpy"), cash)
    elif trades:
        latest_price = _to_float(trades[-1].get("price_jpy"))
        latest_equity = _to_float(trades[-1].get("total_equity_jpy"), cash)

    pnl_jpy = latest_equity - config.INITIAL_BALANCE_JPY
    pnl_pct = (pnl_jpy / config.INITIAL_BALANCE_JPY) * 100.0 if config.INITIAL_BALANCE_JPY > 0 else 0.0
    pnl_icon = "📈" if pnl_jpy > 0 else ("📉" if pnl_jpy < 0 else "➖")

    buy_count = sum(1 for t in trades if (t.get("action") or "").upper() == "BUY")
    sell_count = sum(1 for t in trades if (t.get("action") or "").upper() == "SELL")
    hold_count = sum(1 for t in trades if (t.get("action") or "").upper() == "HOLD")

    updated_dt = _parse_iso(str(state.get("updated_at", "")))
    updated_str = updated_dt.strftime("%Y-%m-%d %H:%M:%S JST") if updated_dt else str(state.get("updated_at", "-"))
    now_str = datetime.now(JST).strftime("%Y-%m-%d %H:%M:%S JST")

    lines: list[str] = [
        "## 📊 ライブ・シミュレーション ダッシュボード",
        "",
        f"最終ダッシュボード更新: `{now_str}` / 状態更新: `{updated_str}`",
        "",
        "| 項目 | 値 |",
        "| :--- | ---: |",
        f"| **総評価額（現在）** | **{latest_equity:,.2f} 円** |",
        f"| **損益（初期 {config.INITIAL_BALANCE_JPY:,.0f} 円比）** | {pnl_icon} **{pnl_jpy:+,.2f} 円（{pnl_pct:+.2f}%）** |",
        f"| **最新 BTC/JPY 価格** | {latest_price:,.0f} 円 |" if latest_price > 0 else "| **最新 BTC/JPY 価格** | - |",
        f"| **現金残高（JPY）** | {cash:,.2f} 円 |",
        f"| **BTC 保有量** | {btc:.8f} BTC |",
        f"| **平均取得単価** | {avg_entry:,.0f} 円 |" if avg_entry > 0 else "| **平均取得単価** | - |",
        f"| **損切り / 利確ライン** | {f'{float(sl):,.0f} 円' if sl else '-'} / {f'{float(tp):,.0f} 円' if tp else '-'} |",
        f"| **判定回数（BUY / SELL / HOLD）** | {buy_count} / {sell_count} / {hold_count}（監視ログ {len(price_rows)} 件） |",
        "",
    ]

    if has_chart and include_chart_image:
        lines.extend(
            [
                "### 📈 価格・総評価額推移グラフ",
                "",
                "![BTC/JPY & Equity Chart](./chart.png)",
                "",
            ]
        )

    lines.extend(
        [
            "### 🧾 直近の Gemini 売買判定ログ（最新15件）",
            "",
            "| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |",
            "| :--- | :---: | ---: | ---: | ---: | ---: | :--- |",
        ]
    )

    recent_trades = list(reversed(trades[-15:]))
    if not recent_trades:
        lines.append("| - | - | - | - | - | - | まだ履歴がありません |")
    else:
        for t in recent_trades:
            dt = _parse_iso(t.get("timestamp", ""))
            t_str = dt.strftime("%m/%d %H:%M") if dt else (t.get("timestamp", "")[:16])
            act = _action_badge(t.get("action", ""))
            px = _to_float(t.get("price_jpy"))
            fee = _to_float(t.get("fee_jpy"))
            eq = _to_float(t.get("total_equity_jpy"))
            conf = _to_float(t.get("confidence"))
            reason = (t.get("reason") or "").replace("|", "｜").replace("\n", " ").strip()
            lines.append(
                f"| {t_str} | {act} | {px:,.0f} | {fee:,.2f} | {eq:,.2f} | {conf:.2f} | {reason} |"
            )

    return "\n".join(lines)


def update_readme(dashboard_md: str) -> None:
    block = f"{START_MARKER}\n{dashboard_md}\n{END_MARKER}"
    if README_FILE.exists():
        content = README_FILE.read_text(encoding="utf-8")
    else:
        content = "# crypto_sim\n\n"

    if START_MARKER in content and END_MARKER in content:
        before = content.split(START_MARKER, 1)[0]
        after = content.split(END_MARKER, 1)[1]
        new_content = f"{before}{block}{after}"
    else:
        # Insert right after the first H1 heading line
        lines = content.splitlines(keepends=True)
        if lines and lines[0].startswith("# "):
            new_content = f"{lines[0]}\n{block}\n\n{''.join(lines[1:]).lstrip()}"
        else:
            new_content = f"{block}\n\n{content}"

    README_FILE.write_text(new_content, encoding="utf-8")


def write_github_summary(summary_md: str) -> None:
    summary_path = os.getenv("GITHUB_STEP_SUMMARY", "").strip()
    if not summary_path:
        return
    with Path(summary_path).open("a", encoding="utf-8") as f:
        f.write(summary_md + "\n")


def main() -> None:
    state = load_state()
    trades = load_trades()
    price_rows = load_price_log()

    has_chart = generate_chart(state, trades, price_rows)
    readme_md = build_dashboard_markdown(state, trades, price_rows, has_chart=has_chart, include_chart_image=True)
    update_readme(readme_md)

    # GitHub Step Summary doesn't resolve relative repo images reliably, so omit image tag there
    summary_md = build_dashboard_markdown(state, trades, price_rows, has_chart=False, include_chart_image=False)
    write_github_summary(summary_md)
    print(f"Dashboard updated: README.md (chart_generated={has_chart}, trades={len(trades)}, price_logs={len(price_rows)})")


if __name__ == "__main__":
    main()
