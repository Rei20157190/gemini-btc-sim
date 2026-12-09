# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 10:58:46 JST` / 状態更新: `2026-12-09 10:56:02 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,073.56 円** |
| **損益（初期 50,000 円比）** | 📉 **-926.44 円（-1.85%）** |
| **最新 BTC/JPY 価格** | 7,682,833 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00638743 BTC |
| **平均取得単価** | 7,665,730 円 |
| **損切り / 利確ライン** | 7,580,000 円 / 7,730,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 10 / 9 / 137（監視ログ 2476 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 10:56 | ⚪ HOLD | 7,675,570 | 0.00 | 49,027.17 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、SMA5>SMA20のトレンドが継続中なためポジションを維持します。 |
| 12/09 10:50 | ⚪ HOLD | 7,671,168 | 0.00 | 49,008.28 | 0.65 | [gemini-3.5-flash-lite] 含み益がまだ0.5%未満で、SMA5>SMA20のトレンドが継続中のためポジションを保持します。 |
| 12/09 10:45 | ⚪ HOLD | 7,642,173 | 0.00 | 48,854.11 | 0.65 | [gemini-3.5-flash-lite] 含み損が0.31%で利益確定ライン（0.5%以上）に達しておらず、トレンドも明確な崩壊がないためHOLD。 |
| 12/09 10:41 | ⚪ HOLD | 7,634,786 | 0.00 | 48,747.73 | 0.50 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20が収斂しており明確なトレンド崩壊ではないためHOLDします。 |
| 12/09 10:36 | ⚪ HOLD | 7,646,588 | 0.00 | 48,805.99 | 0.65 | [gemini-3.5-flash-lite] 含み損が-0.25%であり、利食いラインや損切ラインに未到達。SMA5>SMA20で上昇トレンド維持中のためホールド。 |
| 12/09 10:30 | ⚪ HOLD | 7,628,182 | 0.00 | 48,724.47 | 0.60 | [gemini-3.5-flash-lite] 含み損益率が条件に満たず、SMA5とSMA20が収束気味のため様子見。 |
| 12/09 10:26 | ⚪ HOLD | 7,630,000 | 0.00 | 48,779.35 | 0.60 | [gemini-3.5-flash-lite] 含み損が0.5%未満であり、SMA5とSMA20が収斂中で明確なトレンド崩壊が見られないためホールド。 |
| 12/09 10:20 | ⚪ HOLD | 7,627,751 | 0.00 | 48,723.89 | 0.60 | [gemini-3.5-flash-lite] 含み損が約-0.5%で推移。SMA5とSMA20が収束し明確なトレンドが出ていないため様子見。 |
| 12/09 10:15 | ⚪ HOLD | 7,640,029 | 0.00 | 48,792.99 | 0.65 | [gemini-3.5-flash-lite] SMA5>SMA20で上昇モメンタム維持。含み損が許容範囲内でトレンド継続中のためHOLD。 |
| 12/09 10:11 | ⚪ HOLD | 7,635,925 | 0.00 | 48,773.94 | 0.65 | [gemini-3.5-flash-lite] 含み損が-0.38%でロスカット水準に達しておらず、SMA5>SMA20を維持しているため様子見。 |
| 12/09 10:06 | ⚪ HOLD | 7,628,145 | 0.00 | 48,724.24 | 0.60 | [gemini-3.5-flash-lite] 含み損が0.5%未満でモメンタムも方向感に乏しいため、現状はポジションを保持して様子見します。 |
| 12/09 10:01 | ⚪ HOLD | 7,631,178 | 0.00 | 48,757.90 | 0.60 | [gemini-3.5-flash-lite] 含み損が約-0.45%であり、利益確定条件（>=0.5%）や明確な損切条件に達していないためホールドします。 |
| 12/09 09:56 | ⚪ HOLD | 7,640,349 | 0.00 | 48,789.12 | 0.60 | [gemini-3.5-flash-lite] 含み損が-0.33%で損益率が条件未達、SMA5とSMA20の関係は維持されており様子見。 |
| 12/09 09:51 | ⚪ HOLD | 7,644,215 | 0.00 | 48,826.88 | 0.65 | [gemini-3.5-flash-lite] 含み損が僅かに残っており、SMA5>SMA20のトレンドは継続中のため様子見してホールドします。 |
| 12/09 09:45 | 🟢 BUY | 7,656,531 | 58.76 | 48,891.82 | 0.82 | [gemini-3.5-flash-lite] SMA5>SMA20で上昇モメンタムがあり、RSIも60.4と買付基準を満たすためBUY。 |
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
