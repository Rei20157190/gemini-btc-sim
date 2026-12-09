# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 16:58:42 JST` / 状態更新: `2026-12-09 16:56:12 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,653.93 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,346.07 円（-2.69%）** |
| **最新 BTC/JPY 価格** | 7,788,420 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00624751 BTC |
| **平均取得単価** | 7,786,227 円 |
| **損切り / 利確ライン** | 7,710,000 円 / 7,870,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 16 / 15 / 205（監視ログ 3742 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 16:56 | ⚪ HOLD | 7,796,001 | 0.00 | 48,668.09 | 0.65 | [gemini-3.5-flash-lite] 含み益がまだ目標の0.5%に達しておらず、SMA5>SMA20のトレンドが継続しているためホールドします。 |
| 12/09 16:50 | ⚪ HOLD | 7,791,859 | 0.00 | 48,695.05 | 0.65 | [gemini-3.5-flash-lite] 含み益がまだ目標の0.5%に達しておらず、SMA5がSMA20の上にあるため保有を継続します。 |
| 12/09 16:45 | ⚪ HOLD | 7,792,353 | 0.00 | 48,678.90 | 0.60 | [gemini-3.5-flash-lite] 含み益はプラスですが、利益率が0.5%未満であり上昇モメンタムも継続中なため保有を継続します。 |
| 12/09 16:41 | ⚪ HOLD | 7,782,687 | 0.00 | 48,602.72 | 0.70 | [gemini-3.5-flash-lite] 含み損が浅く、SMA5>SMA20で上昇トレンド継続中のためポジションを維持します。 |
| 12/09 16:36 | ⚪ HOLD | 7,780,000 | 0.00 | 48,605.62 | 0.60 | [gemini-3.5-flash-lite] 含み損がわずかで、SMA5>SMA20のトレンドは継続中のためポジションを維持します。 |
| 12/09 16:31 | ⚪ HOLD | 7,788,309 | 0.00 | 48,651.89 | 0.60 | [gemini-3.5-flash-lite] RSIは70.03と買われすぎ水準に達しているが、利益率が0.5%未満で上昇モメンタムも継続中のためHOLD。 |
| 12/09 16:25 | 🟢 BUY | 7,776,883 | 58.37 | 48,576.43 | 0.75 | [gemini-3.5-flash-lite] SMA5 > SMA20を維持しており上昇トレンド中。RSI14も66.8で過熱感はまだ許容範囲内。新規買いエントリーを実施。 |
| 12/09 16:20 | ⚪ HOLD | 7,779,978 | 0.00 | 48,644.49 | 0.80 | [gemini-3.5-flash-lite] RSI14が69.86と買われすぎ水準に接近しており、高値圏での調整リスクがあるため新規買いは見送ります。 |
| 12/09 16:15 | ⚪ HOLD | 7,751,135 | 0.00 | 48,644.49 | 0.60 | [gemini-3.5-flash-lite] SMA5はSMA20の上方にあるが、直近ローソク足で連続して下落し勢いが弱まっているため様子見。 |
| 12/09 16:13 | ⚪ HOLD | 7,776,208 | 0.00 | 48,644.49 | 0.75 | [gemini-3.5-flash-lite] RSIが70.67と買われすぎ水準にあり、直近ローソク足で陰線が出て勢いが緩慢なため新規買いは様子見。 |
| 12/09 16:08 | ⚪ HOLD | 7,799,793 | 0.00 | 48,644.49 | 0.80 | [gemini-3.5-flash-lite] RSI14が80.52と買われすぎの水準にあるため、高値掴みを避けるために新規の買いは見送りHOLDします。 |
| 12/09 16:08 | ⚪ HOLD | 7,754,218 | 0.00 | 48,644.49 | 0.80 | [gemini-3.5-flash-lite] RSIが73.43と買われすぎ水準に達しており、追随買いはリスクが高いため様子見します。 |
| 12/09 16:08 | 🔴 SELL | 7,715,158 | 58.44 | 48,644.49 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.5%を超え、RSIが約69.4と高水準に達したため利益確定の売りを行います。 |
| 12/09 16:06 | ⚪ HOLD | 7,695,509 | 0.00 | 48,603.47 | 0.70 | [gemini-3.5-flash-lite] 含み益は出ていますが目標の0.5%に達しておらず、SMA5が上回る上昇トレンド継続中のため様子見とします。 |
| 12/09 16:01 | ⚪ HOLD | 7,692,758 | 0.00 | 48,580.08 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満かつRSIが61.9で勢いが持続しているため、利益確定条件を満たさずポジションを維持する。 |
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
