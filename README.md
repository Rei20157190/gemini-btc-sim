# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 05:14:03 JST` / 状態更新: `2026-12-09 05:11:39 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,383.24 円** |
| **損益（初期 50,000 円比）** | 📉 **-616.76 円（-1.23%）** |
| **最新 BTC/JPY 価格** | 7,680,001 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00643011 BTC |
| **平均取得単価** | 7,658,420 円 |
| **損切り / 利確ライン** | 7,575,000 円 / 7,720,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 8 / 7 / 71（監視ログ 1264 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 05:11 | ⚪ HOLD | 7,686,017 | 0.00 | 49,417.58 | 0.65 | [gemini-3.5-flash-lite] 含み益は0.36%で目標の0.5%未満、RSIが66.15と高めで上昇の勢いを見極めるためホールド。 |
| 12/09 05:06 | ⚪ HOLD | 7,672,382 | 0.00 | 49,353.94 | 0.70 | [gemini-3.5-flash-lite] 保有中で含み益が0.18%と利食い条件（0.5%以上）に達しておらず、SMA5>SMA20で上昇モメンタム継続のためHOLD。 |
| 12/09 05:01 | ⚪ HOLD | 7,666,042 | 0.00 | 49,293.49 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、SMA5>SMA20で上昇トレンド継続中のため利食いせず様子見。 |
| 12/09 04:56 | ⚪ HOLD | 7,654,885 | 0.00 | 49,240.55 | 0.65 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5とSMA20の近傍で方向感が定まらないため様子見。 |
| 12/09 04:51 | ⚪ HOLD | 7,663,505 | 0.00 | 49,238.66 | 0.65 | [gemini-3.5-flash-lite] SMA5 > SMA20を維持しつつも利益率が0.5%未満で勢いが弱いため、様子見を継続します。 |
| 12/09 04:45 | ⚪ HOLD | 7,657,680 | 0.00 | 49,241.64 | 0.60 | [gemini-3.5-flash-lite] 含み損益がほぼゼロで、SMA5>SMA20の上昇トレンドが維持されているため様子見します。 |
| 12/09 04:42 | ⚪ HOLD | 7,661,171 | 0.00 | 49,256.79 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.036%で、利確ラインや損切ラインに未達のためホールドします。 |
| 12/09 04:38 | ⚪ HOLD | 7,685,858 | 0.00 | 49,420.91 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSIが66.6付近と高めだが上昇中のため様子見 |
| 12/09 04:37 | ⚪ HOLD | 7,650,084 | 0.00 | 49,197.58 | 0.72 | [gemini-4-hydrogen] SMA5がSMA20を上回り直近足で反発中。含み損は-0.11%と浅く、トレンド維持のため保有継続。 |
| 12/09 04:36 | ⚪ HOLD | 7,623,613 | 0.00 | 49,017.27 | 0.60 | [gemini-3.5-flash-lite] 含み損が拡大中でトレンドが弱いが、損切ラインには達していないため様子見。 |
| 12/09 04:30 | ⚪ HOLD | 7,633,739 | 0.00 | 49,089.36 | 0.60 | [gemini-3.5-flash-lite] 含み損は小さく、SMA5がSMA20を上回っているため、様子見を継続します。 |
| 12/09 04:25 | ⚪ HOLD | 7,637,278 | 0.00 | 49,090.64 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20の位置関係からトレンドが完全に崩れていないため、様子見します。 |
| 12/09 04:21 | ⚪ HOLD | 7,664,454 | 0.00 | 49,257.73 | 0.65 | [gemini-3.5-flash-lite] RSIが68と高水準ですが利益率が目標に達しておらず、トレンドも破綻していないためポジションを維持します。 |
| 12/09 04:16 | ⚪ HOLD | 7,658,235 | 0.00 | 49,261.77 | 0.65 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5>SMA20のトレンドは継続中だがRSIが69.08と高いため利益確定と利益を追う様子見。 |
| 12/09 04:10 | ⚪ HOLD | 7,671,115 | 0.00 | 49,287.35 | 0.70 | [gemini-3.5-flash-lite] RSIが72.86と買われすぎ圏ですが、上昇トレンド中で利益率が未だ目標に達していないため保有継続します。 |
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
