# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 13:45:00 JST` / 状態更新: `2026-12-10 13:43:41 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,870.31 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,129.69 円（-6.26%）** |
| **最新 BTC/JPY 価格** | 7,896,685 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593700 BTC |
| **平均取得単価** | 7,882,806 円 |
| **損切り / 利確ライン** | 7,837,000 円 / 7,935,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 42 / 41 / 581（監視ログ 9757 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 13:43 | ⚪ HOLD | 7,901,774 | 0.00 | 46,912.83 | 0.65 | [gemini-3.5-flash-lite] 1時間足下落トレンド中であり利食い条件（+0.5%以上）に未達のため保有継続。 |
| 12/10 13:40 | ⚪ HOLD | 7,895,822 | 0.00 | 46,877.49 | 0.65 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中ですが、含み益が0.165%と利食い条件（>=0.5%）に達していないため、今回はHOLDとします。 |
| 12/10 13:37 | ⚪ HOLD | 7,891,596 | 0.00 | 46,852.41 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドですが、含み益が小さくモメンタムも中立的なためポジションを維持します。 |
| 12/10 13:35 | ⚪ HOLD | 7,913,077 | 0.00 | 46,885.20 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.38%で利確条件(0.5%)に未達。1時間足が下降トレンドのため様子見を継続。 |
| 12/10 13:34 | ⚪ HOLD | 7,884,303 | 0.00 | 46,809.10 | 0.60 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、含み益が目標の0.5%未満のため現状はポジションを保持します。 |
| 12/10 13:31 | ⚪ HOLD | 7,874,288 | 0.00 | 46,755.31 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレント中ですが、含み損が浅く、損切・利確ラインに達していないためポジションを維持します。 |
| 12/10 13:28 | ⚪ HOLD | 7,885,566 | 0.00 | 46,816.61 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドですが、含み益はまだ目標に達しておらず、トレンド崩壊の明確な兆候もないため様子見します。 |
| 12/10 13:25 | ⚪ HOLD | 7,888,754 | 0.00 | 46,848.23 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントトレンド中で利益率が0.075%と低いため、様子見を継続する。 |
| 12/10 13:22 | ⚪ HOLD | 7,904,604 | 0.00 | 46,929.63 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満で、1時間足がダウントレント中のため様子見 |
| 12/10 13:18 | ⚪ HOLD | 7,892,177 | 0.00 | 46,887.83 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、1時間足が下降トレンド中でモメンタムが弱いためHOLDします。 |
| 12/10 13:15 | ⚪ HOLD | 7,896,160 | 0.00 | 46,818.63 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中で利益も0.5%未満のため、現状は様子見を継続します。 |
| 12/10 13:13 | ⚪ HOLD | 7,872,644 | 0.00 | 46,747.90 | 0.65 | [gemini-3.5-flash-lite] 1時間足下落トレンド継続中だが、5分足はボリンジャー下限近くでMACDヒストグラムが微増。含み損小幅のためホールド。 |
| 12/10 13:10 | 🟢 BUY | 7,873,346 | 56.16 | 46,731.63 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足はボリンジャー下限割れからRSI35.5と売られ過ぎで反発の兆しがあるため打診買い。 |
| 12/10 13:07 | ⚪ HOLD | 7,885,000 | 0.00 | 46,800.25 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中であり、マクロの悪材料や低調な出来高を考慮し、キャッシュポジションを維持して様子見する。 |
| 12/10 13:04 | ⚪ HOLD | 7,882,036 | 0.00 | 46,800.25 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンドで、マクロ環境やヘッドラインにリスクオフ要因があり慎重を期すため見送り。 |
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
