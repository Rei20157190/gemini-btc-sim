# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-12 02:15:10 JST` / 状態更新: `2026-12-12 02:01:12 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,000.00 円** |
| **損益（初期 50,000 円比）** | ➖ **+0.00 円（+0.00%）** |
| **最新 BTC/JPY 価格** | 7,568,570 円 |
| **現金残高（JPY）** | 50,000.00 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 0 / 0 / 115（監視ログ 8449 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/12 02:01 | ⚪ HOLD | 7,551,210 | 0.00 | 50,000.00 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがDOWNTRENDのため、現金保有時はBUY禁止ルールによりHOLDします。 |
| 12/12 01:45 | ⚪ HOLD | 7,521,239 | 0.00 | 50,000.00 | 0.80 | [gemini-3.5-flash-lite] 上位足1時間足のトレンドがDOWNTRENDであるため、買いシグナルルールに従いHOLDとします。 |
| 12/12 01:30 | ⚪ HOLD | 7,535,192 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 上位足トレンドがDOWNTRENDのため、現金保有時はBUY禁止ルールに従いHOLDとします。 |
| 12/12 01:15 | ⚪ HOLD | 7,535,192 | 0.00 | 50,000.00 | 0.80 | [gemini-3.5-flash-lite] 上位足トレンドがダウントレンド中のため、新規買いは見送り様子見（HOLD）。 |
| 12/12 01:01 | ⚪ HOLD | 7,545,695 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足のトレンドがDOWNTRENDのため、現金保有時はBUY禁止ルールにより見送り。 |
| 12/12 00:54 | ⚪ HOLD | 7,550,000 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash] 1時間足トレンドがDOWNTRENDのためルールに基づき買いは見送り。反発局面だが下降トレンド継続リスクが高いためHOLD。 |
| 12/12 00:45 | ⚪ HOLD | 7,486,709 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、キャッシュ保有時は押し目買いの条件を満たさないためHOLD。 |
| 12/12 00:42 | ⚪ HOLD | 7,505,192 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTREND中のため現金ポジションで様子見。新規買いはトレンド転換待ち。 |
| 12/12 00:31 | ⚪ HOLD | 7,458,167 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、新規買い条件を満たさないため待機します。 |
| 12/12 00:22 | ⚪ HOLD | 7,449,000 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中のため、買いのエントリーは見送ります（キャッシュ保有中）。 |
| 12/12 00:15 | ⚪ HOLD | 7,402,950 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ルールに従いキャッシュ保有時は買いを見送る。 |
| 12/12 00:13 | ⚪ HOLD | 7,431,013 | 0.00 | 50,000.00 | 0.90 | [gemini-4-hydrogen] 1時間足がDOWNTRENDで15分足もSMA5<SMA20かつMACD負圏のため、下落中の逆張りを避けHOLD。 |
| 12/12 00:01 | ⚪ HOLD | 7,379,582 | 0.00 | 50,000.00 | 0.95 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ルールに従い現金保有時は買いを見送ります。 |
| 12/11 23:47 | ⚪ HOLD | 7,410,602 | 0.00 | 50,000.00 | 0.95 | [gemini-3.5-flash] 1時間足トレンドがDOWNTRENDであり、ノーポジション時の買い条件を満たさないため静観（HOLD）を維持します。 |
| 12/11 23:36 | ⚪ HOLD | 7,450,001 | 0.00 | 50,000.00 | 0.92 | [gemini-4-hydrogen] 1時間足がDOWNTRENDで15分足もSMA5<SMA20、MACD負圏、RSI33.65と下落基調のため様子見。 |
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
