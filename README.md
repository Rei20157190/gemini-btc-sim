# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 00:28:45 JST` / 状態更新: `2026-12-09 00:23:48 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,867.33 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,132.67 円（-2.27%）** |
| **最新 BTC/JPY 価格** | 7,514,794 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00650567 BTC |
| **平均取得単価** | 7,534,792 円 |
| **損切り / 利確ライン** | 7,450,000 円 / 7,600,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 4 / 3 / 20（監視ログ 350 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 00:23 | ⚪ HOLD | 7,512,891 | 0.00 | 48,871.73 | 0.65 | [gemini-3.5-flash-lite] RSIは31.11と売られすぎ圏ですが、SMA5<SMA20で下落トレンド継続中のため様子見とします。 |
| 12/09 00:18 | ⚪ HOLD | 7,528,912 | 0.00 | 48,991.03 | 0.75 | [gemini-3.5-flash] 含み損は-0.078%と軽微で、RSI14が32.63と売られ過ぎ水準から価格がSMA5付近で下げ止まりを見せているため様子見のHOLD。 |
| 12/09 00:15 | ⚪ HOLD | 7,504,702 | 0.00 | 48,843.31 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準にあるが、SMA5<SMA20の下落トレンド中で含み損も抱えており、明確な反発確認まで様子見。 |
| 12/09 00:10 | ⚪ HOLD | 7,542,237 | 0.00 | 49,044.03 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ圏付近ですが上昇モメンタムが弱く、利益率が目標に達していないため保有を継続します。 |
| 12/09 00:04 | ⚪ HOLD | 7,525,541 | 0.00 | 48,938.80 | 0.65 | [gemini-3.5-flash-lite] RSIが27.76と売られすぎ水準ですが、SMA5<SMA20で下落トレンド継続中のためポジションを維持して様子見します。 |
| 12/09 00:03 | ⚪ HOLD | 7,501,600 | 0.00 | 48,796.93 | 0.60 | [gemini-3.5-flash-lite] RSIが21.8と売られ過ぎですが、SMA5<SMA20の下落トレンドが継続中なため様子見。 |
| 12/09 00:01 | 🟢 BUY | 7,525,750 | 58.82 | 48,937.78 | 0.75 | [gemini-3.5-flash-lite] RSIが27.9と売られ過ぎの水準にあり、直近ローソク足で底固めの反発兆候が見られるため買いエントリーします。 |
| 12/08 23:46 | 🔴 SELL | 7,551,409 | 58.89 | 49,018.85 | 0.85 | [gemini-3.5-flash-lite] トレンドの明確な崩壊と下落モメンタムの継続（SMA5 < SMA20、RSI14 < 30）のため、損失拡大を防ぐために損切りを実行します。 |
| 12/08 23:41 | ⚪ HOLD | 7,577,447 | 0.00 | 49,246.02 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域に近いですが、SMA5<SMA20かつ下落トレンドが継続中なため様子見。 |
| 12/08 23:36 | 🟢 BUY | 7,603,938 | 59.37 | 49,409.25 | 0.72 | [gemini-3.5-flash-lite] RSIが34.7と売られすぎ水準にあり、下値での反発狙いの押し目買いチャンスと判断しました。 |
| 12/08 23:34 | ⚪ HOLD | 7,625,825 | 0.00 | 49,478.52 | 0.60 | [gemini-3.5-flash-lite] SMA5がSMA20を下回り下落トレンド中であり、RSIも41付近のため様子見。 |
| 12/08 23:34 | 🔴 SELL | 7,595,494 | 59.45 | 49,478.52 | 0.85 | [gemini-3.5-flash-lite] SMA5がSMA20を下回り、トレンド悪化と含み損拡大のため損失をカットする。 |
| 12/08 23:19 | ⚪ HOLD | 7,645,429 | 0.00 | 49,870.23 | 0.60 | [gemini-3.5-flash-lite] 含み損益が小さく、SMA5とSMA20が交錯しており明確なトレンドが出ていないため様子見。 |
| 12/08 23:14 | ⚪ HOLD | 7,660,000 | 0.00 | 49,958.67 | 0.72 | 含み益0.187%で利確目標未達。SMA5>SMA20、価格もSMA5上でRSI50.88と中立のため、利確・損切り基準まで保有を継続。 |
| 12/08 23:08 | ⚪ HOLD | 7,638,268 | 0.00 | 49,868.65 | 0.65 | [gemini-3.5-flash-lite] 含み損がわずかで、SMA5がSMA20を下回り始めたもののトレンドが明確に崩れていないため様子見。 |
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
