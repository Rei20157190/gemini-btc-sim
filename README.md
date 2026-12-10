# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 19:59:48 JST` / 状態更新: `2026-12-10 19:59:01 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **45,905.14 円** |
| **損益（初期 50,000 円比）** | 📉 **-4,094.86 円（-8.19%）** |
| **最新 BTC/JPY 価格** | 7,729,987 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593858 BTC |
| **平均取得単価** | 7,704,671 円 |
| **損切り / 利確ライン** | 7,628,000 円 / 7,820,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 48 / 47 / 698（監視ログ 11856 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 19:59 | ⚪ HOLD | 7,726,293 | 0.00 | 45,874.08 | 0.75 | [gemini-3.5-flash] 含み益+0.281%で目標の0.5%未達。5分足はSMA5>SMA20かつMACD陽転で上昇維持中のためポジション継続。 |
| 12/10 19:55 | ⚪ HOLD | 7,723,541 | 0.00 | 45,871.72 | 0.60 | [gemini-3.5-flash-lite] 1時間足が下落トレンド中のため利益確定ライン（+0.5%）未達ながら様子見を継続する。 |
| 12/10 19:52 | ⚪ HOLD | 7,716,998 | 0.00 | 45,829.92 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントトレンド中で利益率は0.16%と目標の0.5%未満のため、様子見を継続します。 |
| 12/10 19:49 | ⚪ HOLD | 7,719,617 | 0.00 | 45,820.15 | 0.60 | [gemini-3.5-flash-lite] 1時間足はDOWNTRENDだが5分足のSMA5>SMA20で含み益が0.2%未満のため保持を継続する。 |
| 12/10 19:46 | ⚪ HOLD | 7,712,532 | 0.00 | 45,797.57 | 0.80 | [gemini-3.5-flash] 含み益は0.1%と利確基準の0.5%未満で、5分足SMA5>SMA20およびMACDヒストグラムも正を維持しているためポジションを保持します。 |
| 12/10 19:43 | ⚪ HOLD | 7,721,027 | 0.00 | 45,852.61 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中ですが利益率は未だ0.21%で利確条件（0.5%以上）に達しておらず、トレンド崩壊も未確認のためHOLD。 |
| 12/10 19:40 | ⚪ HOLD | 7,715,935 | 0.00 | 45,823.16 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントトレンド中だが、利益率がターゲットに未達かつ5分足はSMA5>SMA20で踏みとどまっているため保有継続。 |
| 12/10 19:37 | ⚪ HOLD | 7,718,133 | 0.00 | 45,845.83 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満で、上位足がダウントレンドのため様子見継続。 |
| 12/10 19:34 | ⚪ HOLD | 7,720,001 | 0.00 | 45,845.84 | 0.65 | [gemini-3.5-flash-lite] 上位足は下降トレンドですが5分足はSMA5>SMA20で推移。含み益が0.2%未満かつ利確条件に達していないためホールドします。 |
| 12/10 19:30 | ⚪ HOLD | 7,721,138 | 0.00 | 45,847.22 | 0.65 | [gemini-3.5-flash-lite] 含み益が目標の0.5%未満で上位足がダウントレンドのため、様子見を継続します。 |
| 12/10 19:28 | ⚪ HOLD | 7,715,865 | 0.00 | 45,807.66 | 0.60 | [gemini-3.5-flash-lite] 1h足はダウントレンド中だが利益率がまだ0.145%で条件未達。モメンタムも微増のため様子見。 |
| 12/10 19:25 | ⚪ HOLD | 7,719,998 | 0.00 | 45,845.83 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で利益率が要件（0.5%）に未達のためホールドを継続します。 |
| 12/10 19:22 | ⚪ HOLD | 7,710,000 | 0.00 | 45,823.79 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレント中で利益確定の条件（unrealized_pnl >= 0.5%）未達のため、現状は保有を継続する。 |
| 12/10 19:19 | ⚪ HOLD | 7,706,525 | 0.00 | 45,776.70 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.024%と浅く、1時間足はDOWNTREND中のため、トレンド転換や明確な利食い・損切り条件を満たすまで様子見。 |
| 12/10 19:16 | ⚪ HOLD | 7,702,235 | 0.00 | 45,736.98 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントトレンド中ですが損益率やモメンタムが条件に満たないため、ポジションを維持して様子見します。 |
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
