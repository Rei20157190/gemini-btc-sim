# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 06:28:44 JST` / 状態更新: `2026-12-09 06:26:20 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,041.72 円** |
| **損益（初期 50,000 円比）** | 📉 **-958.28 円（-1.92%）** |
| **最新 BTC/JPY 価格** | 7,624,989 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00643011 BTC |
| **平均取得単価** | 7,658,420 円 |
| **損切り / 利確ライン** | 7,575,000 円 / 7,720,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 8 / 7 / 86（監視ログ 1522 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 06:26 | ⚪ HOLD | 7,632,125 | 0.00 | 49,076.78 | 0.65 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5<SMA20の下落トレンド中で損切りラインに達していないためホールドします。 |
| 12/09 06:21 | ⚪ HOLD | 7,636,089 | 0.00 | 49,100.72 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5がSMA20の下方にありつつも小康状態のため自動ロスカットに任せて様子見します。 |
| 12/09 06:15 | ⚪ HOLD | 7,634,961 | 0.00 | 49,099.06 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5がSMA20の下方にあり、トレンド明確な崩壊や利確条件を満たさないため様子見。 |
| 12/09 06:13 | ⚪ HOLD | 7,626,653 | 0.00 | 49,041.17 | 0.60 | [gemini-3.5-flash-lite] SMA5はSMA5の下に位置しトレンドは弱いが、含み損が0.5%未満であり直近の下落が小幅なため様子見。 |
| 12/09 06:08 | ⚪ HOLD | 7,632,402 | 0.00 | 49,088.12 | 0.60 | [gemini-3.5-flash-lite] 含み損は出ていますが、SMA5がSMA20を下回っており明確なトレンド崩壊には至っていないため様子見。 |
| 12/09 06:02 | ⚪ HOLD | 7,620,778 | 0.00 | 48,998.21 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますがSMA5<SMA20のトレンド継続中で明確な損切り条件には達していないため様子見。 |
| 12/09 05:56 | ⚪ HOLD | 7,641,976 | 0.00 | 49,089.27 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5<SMA20かつRSI中立のため、トレンド明確な崩壊まで一旦様子見。 |
| 12/09 05:51 | ⚪ HOLD | 7,647,220 | 0.00 | 49,136.28 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5がSMA5<SMA20の下落トレンド中でありつつもRSIが50付近で落ち着いており様子見。 |
| 12/09 05:45 | ⚪ HOLD | 7,652,057 | 0.00 | 49,166.92 | 0.65 | [gemini-3.5-flash-lite] SMA5がSMA20の下に微減し、利益確定・損切りの条件を満たさないため様子見します。 |
| 12/09 05:41 | ⚪ HOLD | 7,672,354 | 0.00 | 49,334.07 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.18%と目標の0.5%未満であり、SMA5>SMA20でモメンタムも継続しているためホールドして様子見。 |
| 12/09 05:36 | ⚪ HOLD | 7,663,093 | 0.00 | 49,268.47 | 0.60 | [gemini-3.5-flash-lite] 含み益が小さく、SMA5がSMA5<SMA20の傾向でモメンタムが弱いため、様子見を継続します。 |
| 12/09 05:30 | ⚪ HOLD | 7,671,759 | 0.00 | 49,330.45 | 0.65 | [gemini-3.5-flash-lite] 含み益がまだ0.5%未満で、SMA5>SMA20を維持しているため自動TP/SLに委ねてホールドします。 |
| 12/09 05:26 | ⚪ HOLD | 7,661,956 | 0.00 | 49,267.24 | 0.65 | [gemini-3.5-flash-lite] 現在BTCを保有中。含み益は微小で、SMA5がSMA5<SMA20の手前でモメンタムが弱まっているため様子見。 |
| 12/09 05:21 | ⚪ HOLD | 7,675,862 | 0.00 | 49,350.32 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、SMA5>SMA20のトレンドは継続中なためホールドして利益拡大を狙います。 |
| 12/09 05:15 | ⚪ HOLD | 7,671,410 | 0.00 | 49,356.14 | 0.60 | [gemini-3.5-flash-lite] 含み益は出ていますが利食い目標に達しておらず、トレンドも大きく崩れていないため保有を継続します。 |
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
