# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 08:15:04 JST` / 状態更新: `2026-12-10 08:13:46 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,239.26 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,760.74 円（-3.52%）** |
| **最新 BTC/JPY 価格** | 8,095,421 円 |
| **現金残高（JPY）** | 48,239.26 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 36 / 36 / 470（監視ログ 7903 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 08:13 | ⚪ HOLD | 8,090,000 | 0.00 | 48,239.26 | 0.60 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが、5分足で出来高が低く直近ローソク足も下落気味のため一旦様子見。 |
| 12/10 08:10 | ⚪ HOLD | 8,109,033 | 0.00 | 48,239.26 | 0.60 | [gemini-3.5-flash-lite] 1時間足はUPTRENDだがボリュームが低く直近の5分足でMACDヒストグラムが縮小傾向のため様子見。 |
| 12/10 08:07 | ⚪ HOLD | 8,104,153 | 0.00 | 48,239.26 | 0.60 | [gemini-3.5-flash-lite] 現金保有中。1時間足は上昇トレンドだが、5分足のボリューム比率が低く勢いが弱いため、様子見とする。 |
| 12/10 08:04 | ⚪ HOLD | 8,109,119 | 0.00 | 48,239.26 | 0.50 | [gemini-3.5-flash-lite] 現金保有中で1時間足は上昇トレンドだが、5分足のRSIやボリンジャーバンド位置が高めであり様子見 |
| 12/10 08:01 | ⚪ HOLD | 8,112,348 | 0.00 | 48,239.26 | 0.65 | [gemini-3.5-flash-lite] 1時間足はUPTRENDだが、5分足の出来高が低くボリンジャーバンドの上位に位置するため、新規買いは見送り様子見とする。 |
| 12/10 07:57 | ⚪ HOLD | 8,119,518 | 0.00 | 48,239.26 | 0.70 | [gemini-3.5-flash-lite] 1hは上昇トレンドですがボリンジャー位置91.9%と買われ過ぎであり、ボリューム低下のため買いは見送りHOLD。 |
| 12/10 07:54 | ⚪ HOLD | 8,129,740 | 0.00 | 48,239.26 | 0.70 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限超え（position_pct>100%）およびRSI高水準のため、買いの追随を控え様子見。 |
| 12/10 07:50 | ⚪ HOLD | 8,110,902 | 0.00 | 48,239.26 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限付近かつポジション比率88.2%と高く、出来高も低いため新規買いは様子見。 |
| 12/10 07:47 | 🔴 SELL | 8,124,950 | 57.96 | 48,239.26 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.739%に達し、ボリンジャーバンド上限突破(位置108.7%)とモメンタム過熱のため利益確定売を実行。 |
| 12/10 07:45 | ⚪ HOLD | 8,093,972 | 0.00 | 48,113.07 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、含み益が0.335%で利確条件（0.5%以上）に未達であり、モメンタムも継続中のためHOLD |
| 12/10 07:43 | ⚪ HOLD | 8,093,972 | 0.00 | 48,111.02 | 0.60 | [gemini-3.5-flash-lite] 1h上昇トレンド維持も利益率0.335%で利食い基準未達、モメンタムも継続中のためHOLD。 |
| 12/10 07:40 | ⚪ HOLD | 8,100,000 | 0.00 | 48,148.91 | 0.70 | [gemini-3.5-flash-lite] 1hは上昇トレンド継続中ですが、含み益率が利確ライン(0.5%)に未達かつモメンタムも継続中のためHOLD。 |
| 12/10 07:37 | ⚪ HOLD | 8,096,014 | 0.00 | 48,117.29 | 0.65 | [gemini-3.5-flash-lite] 1hは上昇トレンド継続中ですが、含み益が0.36%で利確条件（>=0.5%）未達かつモメンタム低下中のためHOLD。 |
| 12/10 07:34 | ⚪ HOLD | 8,088,343 | 0.00 | 48,079.61 | 0.65 | [gemini-3.5-flash-lite] 含み益が目標の0.5%未満であり、上位足は上昇トレンド中なため保有を継続して様子見する。 |
| 12/10 07:31 | ⚪ HOLD | 8,080,097 | 0.00 | 48,025.13 | 0.70 | [gemini-3.5-flash-lite] 1時間足はUPTRENDだが、含み益が0.5%未満で勢いが弱いため、現状は保有を継続して様子見します。 |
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
