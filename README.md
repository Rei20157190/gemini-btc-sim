# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-11 00:29:50 JST` / 状態更新: `2026-12-11 00:27:51 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **45,546.08 円** |
| **損益（初期 50,000 円比）** | 📉 **-4,453.92 円（-8.91%）** |
| **最新 BTC/JPY 価格** | 7,695,798 円 |
| **現金残高（JPY）** | 45,546.08 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 51 / 51 / 791（監視ログ 13253 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/11 00:27 | ⚪ HOLD | 7,676,977 | 0.00 | 45,546.08 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンドで、RSIやボリンジャーバンドの売られ過ぎ圏に達しつつあるが明確な反転シグナルがなく様子見。 |
| 12/11 00:24 | 🔴 SELL | 7,687,216 | 54.72 | 45,546.08 | 0.80 | [gemini-3.5-flash-lite] 1時間足下落トレンド継続中、5分足でSMA5<SMA20かつMACDヒストグラムが負で勢いが弱まっているため損切り。 |
| 12/11 00:22 | ⚪ HOLD | 7,710,595 | 0.00 | 45,758.54 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントトレンド中で利益確定条件には達していないため、ポジションを維持して様子見します。 |
| 12/11 00:19 | ⚪ HOLD | 7,721,603 | 0.00 | 45,804.78 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中ですが、含み益が0.16%と利確条件（>=0.5%）に未達なため、ポジションを維持します。 |
| 12/11 00:15 | ⚪ HOLD | 7,739,065 | 0.00 | 45,864.10 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドですが含み益が0.38%であり、利食い基準やトレンド崩壊の条件に達していないためホールドします。 |
| 12/11 00:13 | ⚪ HOLD | 7,740,125 | 0.00 | 45,914.66 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.4%未満で利確条件（0.5%以上）に未達であり、5分足は反発中のため様子見を維持する。 |
| 12/11 00:12 | ⚪ HOLD | 7,720,153 | 0.00 | 45,794.00 | 0.65 | [gemini-3.5-flash-lite] 1h足はダウントレントですが5分足はボリンジャー下限付近から反発中で利益確定条件に未達のためホールドします。 |
| 12/11 00:11 | ⚪ HOLD | 7,699,524 | 0.00 | 45,698.75 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中ですが5分足RSIが売られ過ぎ圏にあり、下落モメンタムの様子見のためHOLDとします。 |
| 12/11 00:10 | ⚪ HOLD | 7,719,356 | 0.00 | 45,784.04 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントトレンド中だが、利益率がまだ条件に達しておらずトレンドも急変していないためホールドする。 |
| 12/11 00:10 | 🟢 BUY | 7,699,946 | 54.88 | 45,662.68 | 0.72 | [gemini-3.5-flash-lite] 1hは下落トレンドだが5mでRSI14が30.66、ボリンジャー下限割れと売られ過ぎによる逆張り狙いのエントリー。 |
| 12/11 00:07 | ⚪ HOLD | 7,662,000 | 0.00 | 45,731.15 | 0.72 | [再エントリー待機(209s/300s)] [gemini-3.5-flash-lite] 1hは下落トレンドだが5分足RSIが26.68、ボリンジャー位置-24.9%と強く売られ過ぎており、逆張り買いの好機。 |
| 12/11 00:04 | 🔴 SELL | 7,680,440 | 54.94 | 45,731.15 | 0.85 | [gemini-3.5-flash-lite] 5分足のトレンド悪化（SMA5<SMA20、MACDヒストグラム負）および下位足の急落により、損失カット条件に該当。 |
| 12/11 00:02 | ⚪ HOLD | 7,708,267 | 0.00 | 45,953.85 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足RSIが売られすぎ圏にありトレンド崩壊による損切条件には至らず様子見。 |
| 12/11 00:01 | ⚪ HOLD | 7,754,034 | 0.00 | 46,244.27 | 0.70 | [gemini-3.5-flash-lite] 1時間足は下降トレンドだが、未決済利益が十分ではなく、トレンドブレイクの明確なシグナルもないため現状維持。 |
| 12/10 23:59 | 🟢 BUY | 7,742,545 | 55.45 | 46,147.10 | 0.65 | [gemini-3.5-flash-lite] 1時間足は下降トレンドですが、5分足ボリンジャーバンド下限付近（position_pct 8.0%）かつRSI 39.25と売られ過ぎの水準にあるため逆張りで打診買いします。 |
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
