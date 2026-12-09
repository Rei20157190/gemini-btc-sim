# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 06:44:54 JST` / 状態更新: `2026-12-10 06:42:41 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **47,952.59 円** |
| **損益（初期 50,000 円比）** | 📉 **-2,047.41 円（-4.09%）** |
| **最新 BTC/JPY 価格** | 8,068,310 円 |
| **現金残高（JPY）** | 47,952.59 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 35 / 35 / 442（監視ログ 7394 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 06:42 | ⚪ HOLD | 8,067,174 | 0.00 | 47,952.59 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足はSMA5>SMA20ながら直近で大きな上下動があり様子見が妥当。 |
| 12/10 06:41 | ⚪ HOLD | 8,044,279 | 0.00 | 47,952.59 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドだが5分足の直近ローソク足で急落があり様子見が賢明。 |
| 12/10 06:40 | ⚪ HOLD | 8,016,542 | 0.00 | 47,952.59 | 0.72 | [再エントリー待機(13s/300s)] [gemini-3.5-flash-lite] 1h足UPTRENDで5分足MACDヒストグラムがプラス反転、RSI過売り圏からの戻りを狙い新規買い。 |
| 12/10 06:40 | 🔴 SELL | 7,978,404 | 57.61 | 47,952.59 | 1.00 | [自動損切り] 売気配(7980000円) <= 損切りライン(8005000円) |
| 12/10 06:40 | 🟢 BUY | 8,068,752 | 58.33 | 48,535.07 | 0.75 | [gemini-3.5-flash-lite] 1時間足上昇トレンド、5分足SMA5>SMA20かつMACDヒストグラム好転。押し目買いの条件を満たす。 |
| 12/10 06:37 | ⚪ HOLD | 8,097,966 | 0.00 | 48,612.20 | 0.65 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですが、ボリンジャーバンド位置率が82%と高くボラティリティとリスク管理の観点から今回は様子見とします。 |
| 12/10 06:34 | ⚪ HOLD | 8,081,925 | 0.00 | 48,612.20 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足のRSIやボリンジャーバンド位置が中立的で明確なエントリータイミングを欠くため様子見。 |
| 12/10 06:30 | ⚪ HOLD | 8,077,825 | 0.00 | 48,612.20 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、5分足の出来高が低くモメンタムが弱いため様子見します。 |
| 12/10 06:28 | ⚪ HOLD | 8,079,719 | 0.00 | 48,612.20 | 0.60 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが直近5分の出来高が極端に低く、様子見とします。 |
| 12/10 06:25 | ⚪ HOLD | 8,089,609 | 0.00 | 48,612.20 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足のボリンジャーバンド位置が80%に達し、ボリューム比率も低いため様子見。 |
| 12/10 06:22 | ⚪ HOLD | 8,092,172 | 0.00 | 48,612.20 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、ボリンジャーバンドposition_pctが84.5%と高く買われ過ぎ圏に近いため、新規買いは見送りHOLDとします。 |
| 12/10 06:19 | ⚪ HOLD | 8,103,827 | 0.00 | 48,612.20 | 0.80 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、5分足のボリンジャーバンド位置が97%を超え過熱感があるため様子見します。 |
| 12/10 06:15 | ⚪ HOLD | 8,107,419 | 0.00 | 48,612.20 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド上限付近かつ位置率が99%超と過熱気味のため、新規買いを控え様子見とします。 |
| 12/10 06:14 | ⚪ HOLD | 8,081,888 | 0.00 | 48,612.20 | 0.70 | [gemini-3.5-flash-lite] 上位足はUPTRENDだがボリンジャーバンド位置が85.7%と高く、出来高も弱いため新規買いは見送り様子見。 |
| 12/10 06:10 | ⚪ HOLD | 8,095,770 | 0.00 | 48,612.20 | 0.70 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですがボリンジャーバンド位置が95.3%と高く加熱気味であり、直近の出来高も低調なため様子見。 |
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
