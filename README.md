# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 18:45:10 JST` / 状態更新: `2026-12-10 18:42:47 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **45,905.23 円** |
| **損益（初期 50,000 円比）** | 📉 **-4,094.77 円（-8.19%）** |
| **最新 BTC/JPY 価格** | 7,730,328 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593858 BTC |
| **平均取得単価** | 7,704,671 円 |
| **損切り / 利確ライン** | 7,628,000 円 / 7,820,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 48 / 47 / 673（監視ログ 11434 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 18:42 | ⚪ HOLD | 7,722,743 | 0.00 | 45,851.59 | 0.65 | [gemini-3.5-flash-lite] 含み益は+0.23%で利確条件(>=0.5%)未達。1時間足は下降トレンド中のため様子見を継続。 |
| 12/10 18:39 | ⚪ HOLD | 7,702,143 | 0.00 | 45,772.00 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中であり、含み損益が小さく利確・損切の条件を満たさないためポジションを保持。 |
| 12/10 18:37 | ⚪ HOLD | 7,682,313 | 0.00 | 45,633.72 | 0.60 | [gemini-3.5-flash-lite] 1h足はダウントレンド継続中。含み損は小さく、5分足のRSIも31と売られ過ぎ圏で推移しているため、トレンド崩壊による損切りをせず一時保有を継続。 |
| 12/10 18:34 | ⚪ HOLD | 7,684,496 | 0.00 | 45,634.99 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中だがRSIが低く売られ気味。含み損益が小さくトレンド崩壊条件に達していないため保持。 |
| 12/10 18:31 | ⚪ HOLD | 7,682,143 | 0.00 | 45,621.02 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中。含み損はあるがトレンドやMACDの崩壊シグナルは出ておらず、一旦様子見。 |
| 12/10 18:28 | ⚪ HOLD | 7,692,575 | 0.00 | 45,671.27 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中ですが、5分足で下値模索から小康状態となっており、含み損小幅のためHOLDして様子見。 |
| 12/10 18:25 | ⚪ HOLD | 7,703,265 | 0.00 | 45,739.79 | 0.65 | [gemini-3.5-flash-lite] 1h足は下降トレンドだが5分足で下値模索から小反発中。含み損わずかでトレンド転換を見極めるためHOLD。 |
| 12/10 18:21 | ⚪ HOLD | 7,697,383 | 0.00 | 45,706.54 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレント中ですが売却条件未達かつ5分足は反発気味のためHOLD。 |
| 12/10 18:19 | ⚪ HOLD | 7,677,494 | 0.00 | 45,604.52 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足RSIが25.6と売られ過ぎ領域にあり損切り条件未達のため現状維持。 |
| 12/10 18:15 | ⚪ HOLD | 7,676,081 | 0.00 | 45,589.12 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだがRSI売られ過ぎ圏にあり、含み損小幅のためホールドして様子見。 |
| 12/10 18:13 | ⚪ HOLD | 7,680,919 | 0.00 | 45,585.24 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中ですが、5分足RSIが売られ過ぎ圏にありホールドを継続します。 |
| 12/10 18:10 | ⚪ HOLD | 7,668,828 | 0.00 | 45,499.49 | 0.65 | [gemini-3.5-flash-lite] 1h足はダウントレンドだが、5分足RSIは20.45と超売られ過ぎ領域。下値支持付近でモメンタムの底固めを確認中。 |
| 12/10 18:07 | ⚪ HOLD | 7,669,511 | 0.00 | 45,527.53 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンド継続中。含み損はあるがRSI過売り圏（18.6）のため、損切りラインの手前で様子見する。 |
| 12/10 18:04 | ⚪ HOLD | 7,667,575 | 0.00 | 45,529.34 | 0.70 | [gemini-3.5-flash-lite] 1h足はダウントレンドだが、5分足RSIが18.49と超売られすぎ状態。ボリンジャー下限付近で反発を注視し今回は様子見。 |
| 12/10 18:01 | ⚪ HOLD | 7,679,999 | 0.00 | 45,602.30 | 0.70 | [gemini-3.5-flash-lite] 1時間足は下降トレンド、保有中のためトレンド崩壊または利益確定条件を満たすまでホールド。 |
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
