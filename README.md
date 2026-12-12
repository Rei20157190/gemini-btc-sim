# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-12 16:59:53 JST` / 状態更新: `2026-12-12 16:45:53 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,671,816 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 174（監視ログ 13463 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/12 16:45 | ⚪ HOLD | 7,690,000 | 0.00 | 49,928.05 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが15分足MACDヒストグラムがマイナス圏にあり、買い条件のモメンタム確認を満たさないため様子見 |
| 12/12 16:30 | ⚪ HOLD | 7,671,806 | 0.00 | 49,928.05 | 0.70 | [gemini-3.5-flash-lite] 1h足は上昇トレンドだが15分足MACDヒストグラムがマイナスであり、BUY条件（MACD>0）を満たさないため様子見。 |
| 12/12 16:15 | ⚪ HOLD | 7,695,495 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 現金保有中で1hトレンドは上昇ですが、15分足MACDヒストグラムが負のため買い条件を満たさず様子見。 |
| 12/12 16:01 | ⚪ HOLD | 7,692,403 | 0.00 | 49,928.05 | 0.70 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが15分足のMACDヒストグラムがマイナス圏にあり、条件未達のため様子見。 |
| 12/12 15:45 | ⚪ HOLD | 7,686,239 | 0.00 | 49,928.05 | 0.70 | [gemini-3.5-flash-lite] 1h足は上昇トレンドですが15分足MACDヒストグラムがマイナス圏にあり条件未達のため見送り |
| 12/12 15:30 | ⚪ HOLD | 7,690,222 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 15分足のMACDヒストグラムが負の値であり、買い条件の運動量条件を満たさないため様子見。 |
| 12/12 15:15 | ⚪ HOLD | 7,679,526 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 1h足は上昇トレンドですが、15mのMACDヒストグラムがマイナス圏でモメンタム不十分のため様子見。 |
| 12/12 15:00 | ⚪ HOLD | 7,672,244 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 1h足は上昇トレンドだが15m足のMACDヒストグラムが負のため、条件を満たすまで買いを見送ります。 |
| 12/12 14:45 | ⚪ HOLD | 7,686,073 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 1h足は上昇トレンドですが15mのMACDヒストグラムがマイナス圏にあり、条件が完全に揃わないため見送ります。 |
| 12/12 14:31 | ⚪ HOLD | 7,690,271 | 0.00 | 49,928.05 | 0.65 | [gemini-3.5-flash-lite] 1h足は上昇トレンドですが15分足MACDヒストグラムが負のため、条件を満たさず今回は見送り |
| 12/12 14:15 | ⚪ HOLD | 7,695,884 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが15mのMACDヒストグラムが負でRSIが高くBB位置も高いため新規BUYは見送りHOLDします。 |
| 12/12 14:01 | ⚪ HOLD | 7,690,154 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 15分足MACDヒストグラムが負のため、買い条件を満たさず様子見。 |
| 12/12 13:45 | ⚪ HOLD | 7,714,110 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが15分足RSIが74.25と買われ過ぎ領域にあり、ボリンジャーバンド上限を超過しているため買いを見送り様子見します。 |
| 12/12 13:30 | ⚪ HOLD | 7,689,641 | 0.00 | 49,928.05 | 0.75 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが15分足MACDヒストグラムがマイナスかつRSIが買われすぎ圏に近く、条件未達のため今回は見送り。 |
| 12/12 13:15 | ⚪ HOLD | 7,678,531 | 0.00 | 49,928.05 | 0.70 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが15mのMACDヒストグラムがマイナスでありモメンタム条件を満たさないため様子見 |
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
