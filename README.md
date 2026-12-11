# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-11 10:45:03 JST` / 状態更新: `2026-12-11 10:31:07 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,000.00 円** |
| **損益（初期 50,000 円比）** | ➖ **+0.00 円（+0.00%）** |
| **最新 BTC/JPY 価格** | 7,629,393 円 |
| **現金残高（JPY）** | 50,000.00 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 0 / 0 / 41（監視ログ 3223 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/11 10:31 | ⚪ HOLD | 7,620,506 | 0.00 | 50,000.00 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドが下落トレンド中のため、ルールに従いキャッシュ保有で新規買いは見送ります。 |
| 12/11 10:01 | ⚪ HOLD | 7,649,811 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTREND中のため新規買いは見送り、キャッシュを保持します。 |
| 12/11 09:45 | ⚪ HOLD | 7,606,302 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTREND中のため新規買いは見送り、現金保有で様子見します。 |
| 12/11 09:30 | ⚪ HOLD | 7,580,506 | 0.00 | 50,000.00 | 1.00 | [gemini-3.5-flash-lite] 上位足トレンドがDOWNTRENDのため、現金保有時はBUYを見送り様子見。 |
| 12/11 09:15 | ⚪ HOLD | 7,593,455 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 現金保有中で1時間足がダウントレンドのため、ルールの通り新規買付は行わず様子見（HOLD）とします。 |
| 12/11 09:01 | ⚪ HOLD | 7,585,181 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中のため新規買いは見送り、キャッシュを保持します。 |
| 12/11 08:45 | ⚪ HOLD | 7,596,196 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足トレンドがDOWNTRENDのため、新規BUYは見送ります。 |
| 12/11 08:31 | ⚪ HOLD | 7,618,929 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 上位足トレンドがダウントレンドであり、現ナマ保有時は買わないルールに従いHOLDします。 |
| 12/11 08:15 | ⚪ HOLD | 7,636,228 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中のため現金保有を維持し、買いシグナル出現を待ちます。 |
| 12/11 08:11 | ⚪ HOLD | 7,618,832 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、新規買いの条件を満たさないためキャッシュで待機します。 |
| 12/11 08:01 | ⚪ HOLD | 7,566,517 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、新規買いの条件を満たさないためキャッシュで様子見。 |
| 12/11 07:45 | ⚪ HOLD | 7,599,372 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 上位足がダウントレンド中で現金保有時は買わないルールのため、安全に様子見します。 |
| 12/11 07:43 | ⚪ HOLD | 7,616,534 | 0.00 | 50,000.00 | 0.90 | [gemini-4-hydrogen] 1時間足が下降トレンド、15分足もSMA5<SMA20・MACD負・出来高増の下落中のため様子見。 |
| 12/11 07:30 | ⚪ HOLD | 7,663,400 | 0.00 | 50,000.00 | 0.90 | [gemini-3.5-flash-lite] 上位足(1時間足)がDOWNTRENDのため、現金保有時はBUY禁止のルールに則りHOLDとします。 |
| 12/11 07:15 | ⚪ HOLD | 7,655,606 | 0.00 | 50,000.00 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ルールに従い現金保有時は買いを見送るためHOLD。 |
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
