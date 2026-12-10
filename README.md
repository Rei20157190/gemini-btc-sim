# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 14:15:02 JST` / 状態更新: `2026-12-10 14:13:44 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,690.96 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,309.04 円（-6.62%）** |
| **最新 BTC/JPY 価格** | 7,861,021 円 |
| **現金残高（JPY）** | 46,690.96 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 42 / 42 / 590（監視ログ 9927 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 14:13 | ⚪ HOLD | 7,861,021 | 0.00 | 46,690.96 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で5分足も下落優勢。ボリンジャーバンド下限付近だが明確な反転確認が取れないため様子見。 |
| 12/10 14:10 | ⚪ HOLD | 7,861,040 | 0.00 | 46,690.96 | 0.65 | [再エントリー待機(189s/300s)] [gemini-3.5-flash-lite] 1hは下降トレンドだが5分足でRSIが35以下かつボリンジャー下限割れによる売られ過ぎの短期リバーサルを狙う。 |
| 12/10 14:07 | 🔴 SELL | 7,873,851 | 56.10 | 46,690.96 | 0.75 | [gemini-3.5-flash-lite] 1h足が下落トレンド中で、5分足のSMA5<SMA20かつ直近の下落モメンタム悪化により保有BTCを売り清算 |
| 12/10 14:04 | ⚪ HOLD | 7,859,632 | 0.00 | 46,722.01 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で下落圧力はあるが、RSI低下とMACDヒストグラムのプラス維持から直近の損切り条件には達していないため保持。 |
| 12/10 14:01 | ⚪ HOLD | 7,870,001 | 0.00 | 46,724.19 | 0.70 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中だが、5分足ボリンジャー下限付近で推移。含み損益が小さく様子見。 |
| 12/10 13:58 | ⚪ HOLD | 7,880,320 | 0.00 | 46,787.65 | 0.65 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中で含み損も僅かなため、現状はポジションを維持して様子見する。 |
| 12/10 13:55 | ⚪ HOLD | 7,891,361 | 0.00 | 46,855.59 | 0.60 | [gemini-3.5-flash-lite] 1時間足はDOWNTRENDで利益率はまだ0.11%のため、利益確定条件を満たさずポジションを維持。 |
| 12/10 13:52 | ⚪ HOLD | 7,892,652 | 0.00 | 46,858.67 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドで、米CPI発表やFRB利上げ等の悪材料ニュースがあるため、含み益微小ながら様子見（HOLD）とする。 |
| 12/10 13:49 | ⚪ HOLD | 7,891,360 | 0.00 | 46,868.34 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中であり、利益率がまだ条件に達していないためポジションを保持します。 |
| 12/10 13:45 | ⚪ HOLD | 7,893,424 | 0.00 | 46,859.35 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中だが含み益が0.135%と小さく、利益確定・損切り条件を満たさないためHOLDする。 |
| 12/10 13:43 | ⚪ HOLD | 7,901,774 | 0.00 | 46,912.83 | 0.65 | [gemini-3.5-flash-lite] 1時間足下落トレンド中であり利食い条件（+0.5%以上）に未達のため保有継続。 |
| 12/10 13:40 | ⚪ HOLD | 7,895,822 | 0.00 | 46,877.49 | 0.65 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中ですが、含み益が0.165%と利食い条件（>=0.5%）に達していないため、今回はHOLDとします。 |
| 12/10 13:37 | ⚪ HOLD | 7,891,596 | 0.00 | 46,852.41 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドですが、含み益が小さくモメンタムも中立的なためポジションを維持します。 |
| 12/10 13:35 | ⚪ HOLD | 7,913,077 | 0.00 | 46,885.20 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.38%で利確条件(0.5%)に未達。1時間足が下降トレンドのため様子見を継続。 |
| 12/10 13:34 | ⚪ HOLD | 7,884,303 | 0.00 | 46,809.10 | 0.60 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、含み益が目標の0.5%未満のため現状はポジションを保持します。 |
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
