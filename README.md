# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 18:29:43 JST` / 状態更新: `2026-12-10 18:28:15 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **45,672.16 円** |
| **損益（初期 50,000 円比）** | 📉 **-4,327.84 円（-8.66%）** |
| **最新 BTC/JPY 価格** | 7,692,957 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593858 BTC |
| **平均取得単価** | 7,704,671 円 |
| **損切り / 利確ライン** | 7,628,000 円 / 7,820,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 48 / 47 / 668（監視ログ 11350 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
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
| 12/10 17:58 | ⚪ HOLD | 7,673,834 | 0.00 | 45,564.52 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントトレンドかつ5分足もSMA5<SMA20ですが、RSI14が17と超売られすぎ圏のため、損切ルールの厳格なブレイクダウン確認までは様子見。持分は保持。 |
| 12/10 17:54 | ⚪ HOLD | 7,673,076 | 0.00 | 45,577.59 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域ですが1時間足トレンドは下落中であり、明確な反転シグタル確認まで保有を継続します。 |
| 12/10 17:53 | 🟢 BUY | 7,695,426 | 54.91 | 45,664.19 | 0.72 | [gemini-3.5-flash-lite] 1hは下落ですが5分足がRSI14<18.6、ボリンジャー下限割れと強い売られ過ぎの逆張り好機のため打診買い。 |
| 12/10 17:50 | ⚪ HOLD | 7,690,833 | 0.00 | 45,754.81 | 0.50 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で、5分足RSIも極端な売られすぎですが、明確な反転シグナルやローソク足の安定を確認するまで様子見。 |
| 12/10 17:47 | 🔴 SELL | 7,723,227 | 54.97 | 45,754.81 | 0.78 | [gemini-4-hydrogen] 1時間足下降トレンドの中、5分足SMA5<SMA20かつMACDヒストグラム負値で下落継続のため損切り。 |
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
