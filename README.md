# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 23:28:43 JST` / 状態更新: `2026-12-09 23:24:59 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,882.58 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,117.42 円（-2.23%）** |
| **最新 BTC/JPY 価格** | 8,001,773 円 |
| **現金残高（JPY）** | 48,882.58 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 21 / 21 / 284（監視ログ 5085 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 23:24 | ⚪ HOLD | 7,989,668 | 0.00 | 48,882.58 | 0.65 | [gemini-3.5-flash-lite] SMA5がSMA20を下回っており短期的な下降圧力が残るため、積極的な買いは控え様子見とする。 |
| 12/09 23:19 | ⚪ HOLD | 7,992,403 | 0.00 | 48,882.58 | 0.72 | [gemini-4-hydrogen] SMA5がSMA20を下回り直近価格も下落基調、RSI14は56.67で売られ過ぎでもないため様子見。 |
| 12/09 23:17 | 🔴 SELL | 7,968,406 | 58.73 | 48,882.58 | 0.78 | [gemini-4-hydrogen] SMA5がSMA20を下回り、直近足も連続下落して797万円まで急落。短期トレンド崩れのため損切り決済。 |
| 12/09 23:15 | ⚪ HOLD | 8,003,742 | 0.00 | 49,152.74 | 0.60 | [gemini-3.5-flash-lite] 含み損が-0.32%であり、利益確定条件や損切り条件を満たしていないためポジションを維持します。 |
| 12/09 23:12 | ⚪ HOLD | 7,998,238 | 0.00 | 49,112.49 | 0.65 | [gemini-3.5-flash] SMA5>SMA20の基調を維持しており、含み損-0.39%も許容範囲内のためHOLD継続。 |
| 12/09 23:08 | ⚪ HOLD | 8,023,141 | 0.00 | 49,258.20 | 0.70 | [gemini-3.5-flash-lite] 保有中で含み益条件（>=0.5%）やトレンド崩壊に達していないため、ポジションを維持して様子見します。 |
| 12/09 23:03 | ⚪ HOLD | 8,019,514 | 0.00 | 49,214.86 | 0.72 | [gemini-4-hydrogen] SMA5がSMA20を上回り上昇トレンド継続中。直近足も反発し、含み損は軽微なため保有を継続。 |
| 12/09 23:01 | ⚪ HOLD | 7,994,875 | 0.00 | 49,102.06 | 0.70 | [gemini-3.5-flash] SMA5はSMA20の上に位置しており、損切りライン未到達のため現行ポジションを維持。 |
| 12/09 22:56 | ⚪ HOLD | 8,014,967 | 0.00 | 49,236.59 | 0.75 | [gemini-3.5-flash] 含み損は-0.18%と軽微であり、SMA5がSMA20の上に位置し短期トレンドが崩れていないため静観します。 |
| 12/09 22:51 | ⚪ HOLD | 8,023,742 | 0.00 | 49,307.18 | 0.65 | [gemini-3.5-flash-lite] RSIが69と買われ過ぎ水準に近く、利益が出ていないため様子見します。 |
| 12/09 22:45 | ⚪ HOLD | 8,013,896 | 0.00 | 49,206.12 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20のトレンドは維持されており、利益確定条件に達していないため保有を継続します。 |
| 12/09 22:41 | ⚪ HOLD | 8,029,000 | 0.00 | 49,313.48 | 0.70 | [gemini-3.5-flash-lite] RSIが70を超えて買われすぎ領域に近づいていますが、トレンドは継続中で含み損も僅少なためHOLDします。 |
| 12/09 22:36 | 🟢 BUY | 8,019,774 | 59.18 | 49,233.82 | 0.75 | [gemini-3.5-flash-lite] SMA5 > SMA20で上向きのモメンタムがあり、RSIも過熱圏手前で健全な上昇傾向。 |
| 12/09 22:31 | ⚪ HOLD | 8,023,469 | 0.00 | 49,316.02 | 0.80 | [gemini-3.5-flash-lite] RSI14が73.75と買われすぎ領域に達しており、追随買いにはリスクが高いため今回は見送り。 |
| 12/09 22:26 | ⚪ HOLD | 8,012,003 | 0.00 | 49,316.02 | 0.65 | [gemini-3.5-flash] SMA5がSMA20を上回る上昇過熱中だが、RSI14が70.83と買われ過ぎ領域にあるため押し目を待ちます。 |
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
