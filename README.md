# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-08 15:58:36 JST` / 状態更新: `2026-12-08 15:50:00 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **10,000.00 円** |
| **損益（初期 10,000 円比）** | ➖ **+0.00 円（+0.00%）** |
| **最新 BTC/JPY 価格** | 7,650,880 円 |
| **現金残高（JPY）** | 10,000.00 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 0 / 0 / 5（監視ログ 56 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/08 15:50 | ⚪ HOLD | 7,649,957 | 0.00 | 10,000.00 | 0.50 | SMA5がSMA20を上回り上昇傾向だが、RSIが過熱圏手前であり手数料を考慮して様子見する。 |
| 12/08 15:44 | ⚪ HOLD | 7,650,000 | 0.00 | 10,000.00 | 0.60 | RSIが61とやや買われ気味であり、SMA5とSMA20の上昇は継続しているもののモメンタム確認のため様子見する。 |
| 12/08 15:39 | ⚪ HOLD | 7,645,102 | 0.00 | 10,000.00 | 0.60 | RSIが中立的であり、直近ローソク足がわずかに下落しているため、様子見としてHOLDを選択します。 |
| 12/08 15:10 | ⚪ HOLD | 7,633,878 | 0.00 | 10,000.00 | 0.50 | RSIが中立圏で推移し、直近ローソク足は微減となっているため、様子見としてHOLDを選択します。 |
| 12/08 05:28 | ⚪ HOLD | 7,647,394 | 0.00 | 10,000.00 | 0.60 | RSIは中立圏であり、SMA5とSMA20が接近して明確なトレンドが出ていないため様子見。 |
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
