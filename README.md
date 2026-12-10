# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 23:59:56 JST` / 状態更新: `2026-12-10 23:59:35 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,201.32 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,798.68 円（-7.60%）** |
| **最新 BTC/JPY 価格** | 7,746,283 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00596139 BTC |
| **平均取得単価** | 7,751,847 円 |
| **損切り / 利確ライン** | 7,680,000 円 / 7,880,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 50 / 49 / 780（監視ログ 13105 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 23:59 | 🟢 BUY | 7,742,545 | 55.45 | 46,147.10 | 0.65 | [gemini-3.5-flash-lite] 1時間足は下降トレンドですが、5分足ボリンジャーバンド下限付近（position_pct 8.0%）かつRSI 39.25と売られ過ぎの水準にあるため逆張りで打診買いします。 |
| 12/10 23:58 | ⚪ HOLD | 7,773,075 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントトレンドで、5分足もSMA5<SMA20かつMACD負のため、キャッシュを保持し様子見する。 |
| 12/10 23:58 | ⚪ HOLD | 7,792,606 | 0.00 | 46,211.78 | 0.60 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、かつRSIが売られすぎ圏に達していないため様子見。 |
| 12/10 23:56 | ⚪ HOLD | 7,812,605 | 0.00 | 46,211.78 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、RSIやボリンジャーバンドの位置も明確な逆張り水準に達していないため様子見。 |
| 12/10 23:54 | ⚪ HOLD | 7,792,605 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、5分足もMACDヒストグラムがマイナスかつ出来高が低いため様子見。 |
| 12/10 23:51 | ⚪ HOLD | 7,796,787 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、出来高も弱いため、キャッシュ保有のまま様子見とします。 |
| 12/10 23:49 | ⚪ HOLD | 7,771,453 | 0.00 | 46,211.78 | 0.65 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、かつ5分足もSMA5<SMA20で下向きのため様子見。 |
| 12/10 23:46 | ⚪ HOLD | 7,792,725 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、出来高も低いため、キャッシュ保有時は様子見を継続する。 |
| 12/10 23:45 | ⚪ HOLD | 7,785,424 | 0.00 | 46,211.78 | 0.80 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で、RSIも中立かつMACDヒストグラムが陰性のため、様子見（HOLD）とします。 |
| 12/10 23:43 | ⚪ HOLD | 7,809,897 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、RSIやボリンジャーバンドが過売状態に達していないため、慎重に様子見する。 |
| 12/10 23:40 | ⚪ HOLD | 7,792,518 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントRENDであり、明確な売られ過ぎ・反転サインが見られないため慎重に様子見。 |
| 12/10 23:37 | ⚪ HOLD | 7,790,481 | 0.00 | 46,211.78 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、明確なオーバーソールドからの反転シグナルが未確認のため様子見。 |
| 12/10 23:34 | ⚪ HOLD | 7,799,065 | 0.00 | 46,211.78 | 0.75 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、ネガティブなニュースもあるため現金ポジションを維持し様子見する。 |
| 12/10 23:33 | ⚪ HOLD | 7,822,831 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントRENDであり、現金保有中のため慎重姿勢を維持し見送ります。 |
| 12/10 23:31 | ⚪ HOLD | 7,843,973 | 0.00 | 46,211.78 | 0.75 | [gemini-3.5-flash-lite] 上位足がダウントレンドでボリンジャーバンドの上限（位置94.7%）に達しており、買い条件を満たさないため様子見。 |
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
