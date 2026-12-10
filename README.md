# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 22:15:03 JST` / 状態更新: `2026-12-10 22:13:01 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,007.82 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,992.18 円（-7.98%）** |
| **最新 BTC/JPY 価格** | 7,808,479 円 |
| **現金残高（JPY）** | 46,007.82 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 48 / 48 / 741（監視ログ 12524 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 22:13 | ⚪ HOLD | 7,808,479 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、ボリンジャーバンド上限付近かつボリュームが薄いため、新規買いは見送る。 |
| 12/10 22:09 | ⚪ HOLD | 7,800,000 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、5分足ボリンジャーバンドの上位に位置するため、新規買いは見送り様子見。 |
| 12/10 22:06 | ⚪ HOLD | 7,799,523 | 0.00 | 46,007.82 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で慎重姿勢。現保有なしのため、条件に合致するまで様子見。 |
| 12/10 22:05 | ⚪ HOLD | 7,822,180 | 0.00 | 46,007.82 | 0.80 | [gemini-3.5-flash-lite] 1時間足はDOWNTRENDであり、ボリンジャーバンド上限を超過しているため、新規買いは見送りHOLD。 |
| 12/10 22:04 | ⚪ HOLD | 7,845,911 | 0.00 | 46,007.82 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンドかつRSIが高めでボリンジャーバンド上限を超過しており、慎重姿勢を維持するためHOLD。 |
| 12/10 22:04 | ⚪ HOLD | 7,811,111 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントRENDでボリンジャーバンド上限を超えており、慎重姿勢を維持するためHOLD。 |
| 12/10 22:01 | ⚪ HOLD | 7,790,072 | 0.00 | 46,007.82 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、MACDヒストグラムがマイナスかつ出来高も低調なため様子見。 |
| 12/10 21:58 | ⚪ HOLD | 7,782,901 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、MACDヒストグラムがマイナスで慎重な姿勢が必要なためHOLD。 |
| 12/10 21:55 | ⚪ HOLD | 7,781,437 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、かつ5分足のRSIやMACDヒストグラムが明確な売られすぎ反転を示していないため静観。 |
| 12/10 21:52 | ⚪ HOLD | 7,775,937 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、ボリュームも低調なため慎重に様子見。 |
| 12/10 21:49 | ⚪ HOLD | 7,786,347 | 0.00 | 46,007.82 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントトレンドであり、MACDヒストグラムもマイナスで慎重姿勢を維持するためHOLDとします。 |
| 12/10 21:45 | ⚪ HOLD | 7,792,246 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、ボリンジャーバンド上限付近かつRSIやボリュームも慎重姿勢を要求するためHOLD。 |
| 12/10 21:44 | ⚪ HOLD | 7,802,224 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中であり、ボリンジャーバンド上限（position_pct 123.4%）を超過して過熱感があるため新規買いは様子見。 |
| 12/10 21:41 | ⚪ HOLD | 7,808,152 | 0.00 | 46,007.82 | 0.80 | [gemini-3.5-flash-lite] 上位足はダウントRENDでボリンジャーバンドのポジションが112%を超えており、高値警戒感があるため様子見します。 |
| 12/10 21:40 | ⚪ HOLD | 7,788,072 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足はDOWNTRENDであり、ボリンジャーバンド上限付近でボリュームも低いため様子見。 |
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
