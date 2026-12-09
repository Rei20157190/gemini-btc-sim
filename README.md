# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 09:28:45 JST` / 状態更新: `2026-12-09 09:26:15 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,905.96 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,094.04 円（-2.19%）** |
| **最新 BTC/JPY 価格** | 7,633,420 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00641151 BTC |
| **平均取得単価** | 7,604,816 円 |
| **損切り / 利確ライン** | 7,520,000 円 / 7,675,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 9 / 8 / 121（監視ログ 2158 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 09:26 | ⚪ HOLD | 7,635,176 | 0.00 | 48,953.00 | 0.70 | [gemini-3.5-flash-lite] 含み益は出ていますが目標の0.5%に未達かつ上昇モメンタム継続中のためHOLD |
| 12/09 09:21 | ⚪ HOLD | 7,630,108 | 0.00 | 48,920.51 | 0.60 | [gemini-3.5-flash-lite] 含み益は+0.33%で利確条件(0.5%)に未達、かつSMA5がSMA5<SMA20圏内で方向感を模索中なためHOLDします。 |
| 12/09 09:15 | ⚪ HOLD | 7,623,560 | 0.00 | 48,916.32 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.246%で利食い基準(0.5%)に達しておらず、RSIも中立的なため様子見 |
| 12/09 09:11 | ⚪ HOLD | 7,626,897 | 0.00 | 48,899.92 | 0.65 | [gemini-3.5-flash-lite] 含み益は0.29%で目標の0.5%未満、SMA5>SMA20回復途上のため保有継続して様子見。 |
| 12/09 09:06 | ⚪ HOLD | 7,621,291 | 0.00 | 48,830.06 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満で、SMA5とSMA20の関係やRSI14が中立圏にあるため、様子見を継続。 |
| 12/09 09:01 | ⚪ HOLD | 7,608,454 | 0.00 | 48,798.73 | 0.65 | [gemini-3.5-flash-lite] 含み益が小さく、SMA5<SMA20の状況で方向感が定まらないため様子見。 |
| 12/09 08:57 | 🟢 BUY | 7,595,690 | 58.51 | 48,686.12 | 0.72 | [gemini-3.5-flash-lite] RSI14が39.75と売られ過ぎ圏に近く、下落が落ち着く兆しが見えるため押し目買いを狙います。 |
| 12/09 08:52 | 🔴 SELL | 7,591,928 | 58.58 | 48,758.35 | 0.80 | [gemini-3.5-flash-lite] SMA5がSMA20を下回り下落トレンドが明確で、含み損拡大のため損切りを実行します。 |
| 12/09 08:48 | ⚪ HOLD | 7,616,968 | 0.00 | 48,964.90 | 0.65 | [gemini-3.5-flash-lite] 含み損が約-0.54%ですが、SMA5がSMA20の下方にあり、RSI14が中立圏であるため様子見を継続。 |
| 12/09 08:45 | ⚪ HOLD | 7,640,068 | 0.00 | 49,128.68 | 0.60 | [gemini-3.5-flash-lite] 含み損が許容範囲内で、SMA5とSMA20が収束気味のため様子見。 |
| 12/09 08:41 | ⚪ HOLD | 7,625,494 | 0.00 | 49,054.94 | 0.60 | [gemini-3.5-flash-lite] 含み損は小さく、SMA5がSMA20をわずかに下回るもののRSIは48.7と中立のため様子見します。 |
| 12/09 08:36 | ⚪ HOLD | 7,625,065 | 0.00 | 49,013.13 | 0.60 | [gemini-3.5-flash-lite] 含み損が0.5%未満かつ明確な損切り・利食い条件に達していないため、現在のポジションを維持します。 |
| 12/09 08:30 | ⚪ HOLD | 7,623,000 | 0.00 | 49,026.74 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20の収束中でRSIも中立的であるため様子見。 |
| 12/09 08:26 | ⚪ HOLD | 7,605,360 | 0.00 | 48,903.30 | 0.65 | [gemini-3.5-flash-lite] 含み損が拡大中ですが、SMA5がSMA20を下回りつつもRSI14が41付近と極端な売られ過ぎではないため様子見。 |
| 12/09 08:21 | ⚪ HOLD | 7,627,410 | 0.00 | 49,001.24 | 0.70 | [gemini-3.5-flash-lite] 含み損が0.5%未満であり、SMA5がSMA20を下回り始めたものの明確なトレンド崩壊とは言えず様子見。 |
<!-- DASHBOARD:END -->

bitbank公開API（`https://public.bitbank.cc`）から BTC/JPY の相場データを取得し、Gemini API（`google-genai` SDK）の構造化出力で売買判定を行って、仮想残高 10,000円から24時間シミュレーションを回すPythonスクリプト群です。

## ファイル構成

- `config.py`: 初期資金（10,000円）、ループ間隔（デフォルト900秒）、仮想手数料率（0.1%）、環境変数 `GEMINI_API_KEY` の読み込み
- `market_data.py`: bitbank公開APIの `/{pair}/ticker` および `/{pair}/candlestick/{candle-type}/{YYYYMMDD}` を取得し、SMA5 / SMA20 / RSI14 を計算
- `ai_decider.py`: `google-genai` SDK + Pydantic で `BUY` / `SELL` / `HOLD` を構造化出力。残高不足やBTC保有量0での不正アクションは自動で `HOLD` にフォールバック
- `simulator.py`: `state.json` と `trades.csv` を更新しながら例外処理付きで24時間ループ実行
- `state.json`: 現在の仮想残高・BTC保有量・平均取得単価（自動生成）
- `trades.csv`: 売買履歴と評価額推移ログ（自動生成）

## セットアップ

```powershell
cd C:\Users\rei23\.gemini\antigravity\scratch\crypto_sim
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

`.env.example` を `.env` にコピーし、`GEMINI_API_KEY` を設定してください（または環境変数 `$env:GEMINI_API_KEY` を設定）。

## 実行方法

### 1. 単発テスト（`--once`）

```powershell
# Gemini API を使った本番形式の単発テスト（GEMINI_API_KEY が必要）
.\.venv\Scripts\python.exe simulator.py --once

# APIキーなしで bitbank取得〜仮想約定〜ファイル保存の流れを確認する場合
.\.venv\Scripts\python.exe simulator.py --once --mock-ai
```

### 2. 24時間連続シミュレーション（ローカル実行）

```powershell
# デフォルト（15分間隔 / 24時間）
.\.venv\Scripts\python.exe simulator.py

# 例: 10分間隔（600秒）で24時間実行
.\.venv\Scripts\python.exe simulator.py --interval 600 --duration-hours 24
```

### 3. GitHub Actions でクラウド自動実行（PC電源OFFで稼働）

1. GitHub で **Private リポジトリ**を作成する。
2. リポジトリの `Settings > Secrets and variables > Actions > New repository secret` で、名前 `GEMINI_API_KEY` に API キーを登録する。
3. このフォルダを GitHub に push する（`.env` は `.gitignore` で除外されます）。
4. GitHub の `Actions` タブから `BTC/JPY Paper Trading Simulator` を選び、`Run workflow` で初回テストを実行。以降は15分おきに自動実行され、`state.json` と `trades.csv` が自動でコミットされます。
