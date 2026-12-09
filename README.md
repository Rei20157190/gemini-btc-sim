# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 15:28:46 JST` / 状態更新: `2026-12-09 15:26:17 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,482.51 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,517.49 円（-3.03%）** |
| **最新 BTC/JPY 価格** | 7,679,321 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00631263 BTC |
| **平均取得単価** | 7,680,110 円 |
| **損切り / 利確ライン** | 7,600,000 円 / 7,740,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 15 / 14 / 186（監視ログ 3426 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 15:26 | ⚪ HOLD | 7,679,255 | 0.00 | 48,483.66 | 0.60 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5>SMA20で上昇トレンド維持中のためホールドして様子見。 |
| 12/09 15:21 | ⚪ HOLD | 7,668,584 | 0.00 | 48,415.28 | 0.65 | [gemini-3.5-flash-lite] 含み損が-0.15%で利益が出ておらず、SMA5>SMA20を維持しているため様子見。 |
| 12/09 15:15 | ⚪ HOLD | 7,676,298 | 0.00 | 48,454.20 | 0.65 | [gemini-3.5-flash-lite] SMA5>SMA20で上昇基調だが、含み益条件やモメンタム低下条件を満たしていないため継続保有。 |
| 12/09 15:11 | ⚪ HOLD | 7,661,444 | 0.00 | 48,363.85 | 0.60 | [gemini-3.5-flash-lite] 含み損が0.5%未満で、トレンドの崩れや明確な利益確定のシグナルが見当たらないため様子見。 |
| 12/09 15:06 | ⚪ HOLD | 7,660,661 | 0.00 | 48,358.00 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが損益率やテクニカルの状況から現在のポジションを維持して様子見します。 |
| 12/09 15:01 | ⚪ HOLD | 7,660,410 | 0.00 | 48,360.78 | 0.60 | [gemini-3.5-flash-lite] 含み損が-0.26%で損益率の条件（>=0.5%）を満たさず、SMA5とSMA20が収斂中で明確なトレンド崩壊ではないため様子見。 |
| 12/09 14:56 | ⚪ HOLD | 7,659,339 | 0.00 | 48,373.56 | 0.60 | [gemini-3.5-flash-lite] 含み損が-0.27%であり、損益やトレンドに明確な変化がないためポジションを維持します。 |
| 12/09 14:50 | ⚪ HOLD | 7,661,839 | 0.00 | 48,348.54 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20のトレンドは大きく崩れておらず様子見します。 |
| 12/09 14:45 | ⚪ HOLD | 7,672,243 | 0.00 | 48,451.03 | 0.60 | [gemini-3.5-flash-lite] SMA5はSMA5の上を維持しており上昇基調ですが、含み損益率が条件に達していないためホールドします。 |
| 12/09 14:41 | ⚪ HOLD | 7,670,000 | 0.00 | 48,417.87 | 0.60 | [gemini-3.5-flash-lite] 向上もみあるが含み損児状態で利痊規準に達していないため、線徕で掲位を経由する |
| 12/09 14:36 | ⚪ HOLD | 7,668,802 | 0.00 | 48,410.91 | 0.65 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5>SMA20のトレンド継続中のためポジションを維持します。 |
| 12/09 14:30 | 🟢 BUY | 7,670,894 | 58.18 | 48,413.13 | 0.75 | [gemini-3.5-flash-lite] SMA5がSMA20を上回っており上昇モメンタムが確認できるため。RSIも過熱圏の手前で推移。 |
| 12/09 14:26 | 🔴 SELL | 7,668,950 | 58.25 | 48,481.68 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.5%を超え、RSIが65.75とやや高水準に達したため、利益確定売りに踏み切ります。 |
| 12/09 14:21 | ⚪ HOLD | 7,647,362 | 0.00 | 48,403.29 | 0.65 | [gemini-3.5-flash-lite] 含み益が目標の0.5%に達しておらず、価格はSMA5を下回ったもののトレンドは継続中のため様子見。 |
| 12/09 14:15 | ⚪ HOLD | 7,657,980 | 0.00 | 48,442.58 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.3%で利益確定ライン(0.5%)に未達、かつSMA5とSMA20の関係が維持されているためホールド。 |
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
