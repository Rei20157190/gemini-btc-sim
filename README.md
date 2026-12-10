# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 16:59:49 JST` / 状態更新: `2026-12-10 16:59:41 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,579.32 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,420.68 円（-6.84%）** |
| **最新 BTC/JPY 価格** | 7,817,526 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00596079 BTC |
| **平均取得単価** | 7,829,251 円 |
| **損切り / 利確ライン** | 7,787,000 円 / 7,872,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 44 / 43 / 642（監視ログ 10844 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 16:59 | ⚪ HOLD | 7,817,526 | 0.00 | 46,582.69 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中で含み損小幅。SMA5<SMA20かつMACD負だが、売られ過ぎ水準ではなく明確な崩壊もないためHOLD |
| 12/10 16:56 | ⚪ HOLD | 7,803,782 | 0.00 | 46,545.70 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足RSIが売られ過ぎ圏に近く、現状はトレンド崩壊による損切条件に達していないため保持。 |
| 12/10 16:52 | ⚪ HOLD | 7,819,465 | 0.00 | 46,598.52 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中ですが未だ損益率の条件(-0.125%)を満たさず、明確なトレンド崩壊シグナルもないためHOLD。 |
| 12/10 16:49 | ⚪ HOLD | 7,821,718 | 0.00 | 46,636.92 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中であり、含み損も僅かなため、トレンドの継続・反転を見極めるためホールドします。 |
| 12/10 16:45 | ⚪ HOLD | 7,820,247 | 0.00 | 46,614.84 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドで上値が重いが、現保有の含み損と5分足のRSI・ボリンジャー位置からホールドを継続。 |
| 12/10 16:44 | ⚪ HOLD | 7,815,456 | 0.00 | 46,586.29 | 0.70 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中だがボリンジャー下限付近で推移しており、損切・利確条件に達していないためホールドする。 |
| 12/10 16:41 | ⚪ HOLD | 7,815,470 | 0.00 | 46,586.28 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中だがボリンジャー下限付近で推移。含み損はあるが明確なトレンド崩壊シグナルが出るまで様子見。 |
| 12/10 16:38 | ⚪ HOLD | 7,815,920 | 0.00 | 46,593.04 | 0.70 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続だが、5分足はボリンジャー下限付近で推移。含み損小幅のためホールドして様子見。 |
| 12/10 16:34 | ⚪ HOLD | 7,817,501 | 0.00 | 46,590.65 | 0.65 | [gemini-3.5-flash-lite] 1時間足は下降トレンドで5分足のSMA5<SMA20かつMACD負だが、ボリンジャー下限付近で推移しており様子見。 |
| 12/10 16:31 | ⚪ HOLD | 7,813,043 | 0.00 | 46,575.60 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中だが、5分足RSIが売られすぎ圏に近く、ポジションの含み損とあわせて様子見。 |
| 12/10 16:27 | ⚪ HOLD | 7,825,193 | 0.00 | 46,647.57 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、含み損小幅。現在のポジションを維持し様子見します。 |
| 12/10 16:24 | ⚪ HOLD | 7,818,328 | 0.00 | 46,610.64 | 0.70 | [gemini-3.5-flash-lite] 含み損小幅で、下落トレンド中のためストップロスに達していない現状は保有継続 |
| 12/10 16:21 | 🟢 BUY | 7,819,856 | 56.00 | 46,603.19 | 0.65 | [gemini-3.5-flash-lite] 1時間足下降トレンドだが5分足でRSIが35以下かつボリンジャーバンド下限割れとなり、逆張りで短期の反発狙いの買い。 |
| 12/10 16:18 | ⚪ HOLD | 7,815,000 | 0.00 | 46,668.52 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド。5分足のRSIは低いが下落モメンタムが強く、様子見とする。 |
| 12/10 16:15 | ⚪ HOLD | 7,840,570 | 0.00 | 46,668.52 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で、マクロの方向性が弱いため、キャッシュポジションを維持し様子見します。 |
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
