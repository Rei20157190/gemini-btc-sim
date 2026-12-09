# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 20:28:45 JST` / 状態更新: `2026-12-09 20:26:16 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,777.65 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,222.35 円（-2.44%）** |
| **最新 BTC/JPY 価格** | 7,846,876 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00621834 BTC |
| **平均取得単価** | 7,860,292 円 |
| **損切り / 利確ライン** | 7,780,000 円 / 7,930,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 19 / 18 / 248（監視ログ 4465 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 20:26 | ⚪ HOLD | 7,829,184 | 0.00 | 48,684.52 | 0.60 | [gemini-3.5-flash-lite] 含み損が約-0.4%であり、損益やトレンドが明確な決済・買増しの条件を満たさないため様子見。 |
| 12/09 20:21 | ⚪ HOLD | 7,821,037 | 0.00 | 48,636.82 | 0.65 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20が収斂しておりトレンドの方向感が出るのを待ちます。 |
| 12/09 20:15 | ⚪ HOLD | 7,832,155 | 0.00 | 48,709.26 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20のトレンドが明確に崩れておらず様子見を継続します。 |
| 12/09 20:11 | ⚪ HOLD | 7,831,156 | 0.00 | 48,691.70 | 0.65 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20のトレンドに明確な破綻はなくホールドして様子を見ます。 |
| 12/09 20:06 | ⚪ HOLD | 7,837,191 | 0.00 | 48,734.31 | 0.65 | [gemini-3.5-flash-lite] 含み損が0.5%未満で、SMA5>SMA20のトレンドは維持されているためホールドします。 |
| 12/09 20:01 | ⚪ HOLD | 7,846,559 | 0.00 | 48,792.57 | 0.65 | [gemini-3.5-flash-lite] 含み損が微小で、SMA5>SMA20のトレンドは維持されているため、自動損切・利確ラインに達するまで様子見。 |
| 12/09 19:56 | ⚪ HOLD | 7,839,681 | 0.00 | 48,733.25 | 0.75 | [gemini-3.5-flash] SMA5>SMA20の押し目局面で含み損-0.262%にとどまり、利確・損切りの条件に達していないため保持。 |
| 12/09 19:50 | ⚪ HOLD | 7,841,248 | 0.00 | 48,733.44 | 0.60 | [gemini-3.5-flash-lite] 含み損が許容範囲内で、SMA5がSMA20を上回っているため様子見を継続。 |
| 12/09 19:45 | ⚪ HOLD | 7,834,177 | 0.00 | 48,750.57 | 0.60 | [gemini-3.5-flash-lite] 含み損が0.5%未満で、SMA5は上回っているため様子見を継続する。 |
| 12/09 19:43 | ⚪ HOLD | 7,839,806 | 0.00 | 48,750.57 | 0.70 | [gemini-3.5-flash-lite] 含み損が約-0.26%で損益分岐や目標値に達しておらず、SMA5がSMA20を上回っているため様子見を継続します。 |
| 12/09 19:38 | ⚪ HOLD | 7,871,540 | 0.00 | 48,953.96 | 0.70 | [gemini-3.5-flash-lite] RSIが70を超えて買われすぎ領域に達しているものの、上昇トレンド継続中のため利食い条件には至らず様子見。 |
| 12/09 19:33 | ⚪ HOLD | 7,859,000 | 0.00 | 48,842.63 | 0.72 | [gemini-4-hydrogen] SMA5>SMA20で上昇基調を維持し、価格もSMA5を上回っています。含み損益は微損のため、既存の利確・損切りラインを維持してHOLDします。 |
| 12/09 19:33 | ⚪ HOLD | 7,886,047 | 0.00 | 48,908.87 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSIが68.29と高めですが上昇トレンド継続中のため一旦ホールドします。 |
| 12/09 19:30 | 🟢 BUY | 7,850,860 | 58.65 | 48,805.83 | 0.80 | [gemini-3.5-flash-lite] SMA5 > SMA20かつRSIが適切な水準にあり、上昇トレンドの継続が期待できるため。 |
| 12/09 19:28 | ⚪ HOLD | 7,867,854 | 0.00 | 48,877.99 | 0.65 | [gemini-3.5-flash] SMA5>SMA20で強気トレンドですが、RSI14が72.26と買われ過ぎ水準にあるため高値掴みを避けて静観します。 |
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
