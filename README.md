# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-12 00:15:06 JST` / 状態更新: `2026-12-12 00:13:59 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,000.00 円** |
| **損益（初期 50,000 円比）** | ➖ **+0.00 円（+0.00%）** |
| **最新 BTC/JPY 価格** | 7,410,428 円 |
| **現金残高（JPY）** | 50,000.00 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 0 / 0 / 104（監視ログ 7775 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/12 00:13 | ⚪ HOLD | 7,431,013 | 0.00 | 50,000.00 | 0.90 | [gemini-4-hydrogen] 1時間足がDOWNTRENDで15分足もSMA5<SMA20かつMACD負圏のため、下落中の逆張りを避けHOLD。 |
| 12/12 00:01 | ⚪ HOLD | 7,379,582 | 0.00 | 50,000.00 | 0.95 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ルールに従い現金保有時は買いを見送ります。 |
| 12/11 23:47 | ⚪ HOLD | 7,410,602 | 0.00 | 50,000.00 | 0.95 | [gemini-3.5-flash] 1時間足トレンドがDOWNTRENDであり、ノーポジション時の買い条件を満たさないため静観（HOLD）を維持します。 |
| 12/11 23:36 | ⚪ HOLD | 7,450,001 | 0.00 | 50,000.00 | 0.92 | [gemini-4-hydrogen] 1時間足がDOWNTRENDで15分足もSMA5<SMA20、MACD負圏、RSI33.65と下落基調のため様子見。 |
| 12/11 23:31 | ⚪ HOLD | 7,513,783 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足トレンドがダウントレンドであり、買い条件を満たさないため見送り |
| 12/11 23:15 | ⚪ HOLD | 7,499,403 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、キャッシュ保有時は押し目買いの条件を満たさないためHOLD。 |
| 12/11 23:01 | ⚪ HOLD | 7,507,554 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 上位足トレンドが下降トレンドのため、キャッシュ保有時は新規買付を行わず様子見とします。 |
| 12/11 22:45 | ⚪ HOLD | 7,537,317 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、現シニア保有ゼロのため買い条件を満たさない。様子見。 |
| 12/11 22:31 | ⚪ HOLD | 7,554,323 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTREND中のため新規買いは見送り、キャッシュを保持して安全を優先します。 |
| 12/11 22:15 | ⚪ HOLD | 7,544,024 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中のため新規の買いは見送り、キャッシュを保持して様子見します。 |
| 12/11 22:01 | ⚪ HOLD | 7,535,001 | 0.00 | 50,000.00 | 0.95 | [gemini-3.5-flash] 1時間足が下降トレンド（DOWNTREND）であり、ノーポジション時の買付条件を満たさないため見送り（HOLD）。 |
| 12/11 21:45 | ⚪ HOLD | 7,529,798 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足トレンドがDOWNTRENDであり、キャッシュ保有中のため新規BUY条件を満たさない。様子見。 |
| 12/11 21:31 | ⚪ HOLD | 7,554,001 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足のトレンドが下落トレンドのため、キャッシュ保有時は買いを見送ります。 |
| 12/11 21:15 | ⚪ HOLD | 7,564,727 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTREND中のため新規BUYは見送り、現金保持で様子見します。 |
| 12/11 21:01 | ⚪ HOLD | 7,575,588 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足のトレンドが下落トレンドであり、キャッシュ保有時のBUYルールを満たさないため見送り。 |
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
