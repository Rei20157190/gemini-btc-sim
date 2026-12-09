# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 11:43:55 JST` / 状態更新: `2026-12-09 11:43:25 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,345.07 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,654.93 円（-3.31%）** |
| **最新 BTC/JPY 価格** | 7,586,289 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00637428 BTC |
| **平均取得単価** | 7,615,353 円 |
| **損切り / 利確ライン** | 7,530,000 円 / 7,700,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 12 / 11 / 144（監視ログ 2635 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 11:43 | ⚪ HOLD | 7,590,623 | 0.00 | 48,346.54 | 0.55 | [gemini-3.5-flash-lite] 含み損は小さく、RSI14が39.06と売られ過ぎゾーンに近づいていますがSMA5<SMA20の下降トレンド中のため様子見 |
| 12/09 11:38 | ⚪ HOLD | 7,576,963 | 0.00 | 48,297.68 | 0.65 | [gemini-3.5-flash-lite] RSIが33.31と売られ過ぎ圏にあるが、SMA5<SMA20の下落トレンド継続中のため様子見。 |
| 12/09 11:32 | ⚪ HOLD | 7,582,001 | 0.00 | 48,346.74 | 0.65 | [gemini-3.5-flash-lite] 含み損が続いていますがRSIは売られ過ぎ水域に近づいており、トレンド崩壊による損切ライン到達まで様子見します。 |
| 12/09 11:30 | 🟢 BUY | 7,606,215 | 58.25 | 48,473.30 | 0.72 | [gemini-3.5-flash-lite] RSIが39と売られすぎ圏に接近し下落が鈍化。底固めを狙って買いエントリーします。 |
| 12/09 11:26 | ⚪ HOLD | 7,628,631 | 0.00 | 48,542.38 | 0.65 | [gemini-3.5-flash-lite] SMA5がSMA20を下回り、下降トレンド中でRSIも中立なため、様子見します。 |
| 12/09 11:20 | ⚪ HOLD | 7,629,999 | 0.00 | 48,542.38 | 0.65 | [gemini-3.5-flash-lite] SMA5は上にあるが直近の価格下落トレンドとRSI低下傾向のため、様子見を継続。 |
| 12/09 11:15 | 🔴 SELL | 7,639,938 | 58.32 | 48,542.38 | 0.85 | [gemini-3.5-flash-lite] 含み損が拡大しSMA5がSMA20を下回り下落トレンドに入ったため損失をカットします |
| 12/09 11:09 | ⚪ HOLD | 7,670,000 | 0.00 | 48,728.88 | 0.60 | [gemini-3.5-flash-lite] 含み損益率が条件に満たず、SMAのトレンドも交錯しているため様子見。 |
| 12/09 11:04 | 🟢 BUY | 7,692,595 | 58.79 | 48,925.88 | 0.72 | [gemini-4-hydrogen] SMA5がSMA20を上回り上昇基調。RSI14も70未満で出来高増を伴うため買いエントリー。 |
| 12/09 11:03 | 🔴 SELL | 7,679,669 | 58.86 | 48,994.48 | 0.85 | [gemini-3.5-flash] 含み益が0.64%となり目標の0.5%を超過。RSI14も70.26と買われ過ぎ水準に達しているため利確を確定します。 |
| 12/09 11:01 | ⚪ HOLD | 7,683,457 | 0.00 | 49,077.54 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、SMA5>SMA20で上昇トレンド継続中のため利確せずホールド。 |
| 12/09 10:56 | ⚪ HOLD | 7,675,570 | 0.00 | 49,027.17 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、SMA5>SMA20のトレンドが継続中なためポジションを維持します。 |
| 12/09 10:50 | ⚪ HOLD | 7,671,168 | 0.00 | 49,008.28 | 0.65 | [gemini-3.5-flash-lite] 含み益がまだ0.5%未満で、SMA5>SMA20のトレンドが継続中のためポジションを保持します。 |
| 12/09 10:45 | ⚪ HOLD | 7,642,173 | 0.00 | 48,854.11 | 0.65 | [gemini-3.5-flash-lite] 含み損が0.31%で利益確定ライン（0.5%以上）に達しておらず、トレンドも明確な崩壊がないためHOLD。 |
| 12/09 10:41 | ⚪ HOLD | 7,634,786 | 0.00 | 48,747.73 | 0.50 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20が収斂しており明確なトレンド崩壊ではないためHOLDします。 |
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
