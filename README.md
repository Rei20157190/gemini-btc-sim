# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-12 13:59:50 JST` / 状態更新: `2026-12-12 13:45:52 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,693,908 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 162（監視ログ 12443 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/12 13:45 | ⚪ HOLD | 7,714,110 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが15分足RSIが74.25と買われ過ぎ領域にあり、ボリンジャーバンド上限を超過しているため買いを見送り様子見します。 |
| 12/12 13:30 | ⚪ HOLD | 7,689,641 | 0.00 | 49,928.05 | 0.75 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが15分足MACDヒストグラムがマイナスかつRSIが買われすぎ圏に近く、条件未達のため今回は見送り。 |
| 12/12 13:15 | ⚪ HOLD | 7,678,531 | 0.00 | 49,928.05 | 0.70 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが15mのMACDヒストグラムがマイナスでありモメンタム条件を満たさないため様子見 |
| 12/12 13:01 | ⚪ HOLD | 7,672,781 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが15mのMACDヒストグラムがマイナスであり、BUY条件を満たさないため様子見します。 |
| 12/12 12:45 | ⚪ HOLD | 7,681,227 | 0.00 | 49,928.05 | 0.70 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですが、15分足RSIが69.42と高く過熱圏に近いため、新規BUYは見送りHOLDとします。 |
| 12/12 12:30 | ⚪ HOLD | 7,666,980 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 1h足は上昇トレンドだが15m足のMACDヒストグラムがマイナスであり条件未達のため様子見。 |
| 12/12 12:15 | ⚪ HOLD | 7,670,610 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 15分足RSIが67.41と買われ過ぎゾーンに近く（ルール条件上限40-66）、新規買いは見送り様子見。 |
| 12/12 12:01 | ⚪ HOLD | 7,663,204 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 1hトレンドは上昇ですが短期モメンタムが微減速しており、明確な買いシグナルの条件を満たさないため様子見。 |
| 12/12 11:45 | ⚪ HOLD | 7,675,644 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが15mのRSIが70.83と過熱圏のため新規買は見送り様子見。 |
| 12/12 11:31 | ⚪ HOLD | 7,667,784 | 0.00 | 49,928.05 | 0.70 | [gemini-3.5-flash-lite] RSIが69.43と高水準であり、買い条件（RSI40〜66）を満たさないため見送り、様子見。 |
| 12/12 11:15 | ⚪ HOLD | 7,670,000 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが15mのRSIが70.31と高くBB位置も84.2%のため買い条件に合致せず様子見 |
| 12/12 11:01 | ⚪ HOLD | 7,686,378 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] RSIが73.31と高くBB位置も95.3%で買われ過ぎのため、新規BUYは見送りHOLDします。 |
| 12/12 10:45 | ⚪ HOLD | 7,663,450 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが、RSIが過熱圏手前でボリンジャーバンドposition_pctが89.8%と高いため新規BUY条件を満たさず様子見 |
| 12/12 10:30 | ⚪ HOLD | 7,675,460 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] RSIが73.8、ボリンジャー位置が98.9%と買われ過ぎ領域にあるため、新規BUY条件を満たさず待機。 |
| 12/12 10:15 | ⚪ HOLD | 7,642,847 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、15分足のRSI(68.95)が高くボリンジャーバンド上限(91.2%)に近いため、押し目を待つ。 |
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
