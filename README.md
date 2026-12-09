# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 22:58:44 JST` / 状態更新: `2026-12-09 22:56:32 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,194.37 円** |
| **損益（初期 50,000 円比）** | 📉 **-805.63 円（-1.61%）** |
| **最新 BTC/JPY 価格** | 8,011,049 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00614192 BTC |
| **平均取得単価** | 8,029,409 円 |
| **損切り / 利確ライン** | 7,945,000 円 / 8,100,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 21 / 20 / 277（監視ログ 4979 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 22:56 | ⚪ HOLD | 8,014,967 | 0.00 | 49,236.59 | 0.75 | [gemini-3.5-flash] 含み損は-0.18%と軽微であり、SMA5がSMA20の上に位置し短期トレンドが崩れていないため静観します。 |
| 12/09 22:51 | ⚪ HOLD | 8,023,742 | 0.00 | 49,307.18 | 0.65 | [gemini-3.5-flash-lite] RSIが69と買われ過ぎ水準に近く、利益が出ていないため様子見します。 |
| 12/09 22:45 | ⚪ HOLD | 8,013,896 | 0.00 | 49,206.12 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20のトレンドは維持されており、利益確定条件に達していないため保有を継続します。 |
| 12/09 22:41 | ⚪ HOLD | 8,029,000 | 0.00 | 49,313.48 | 0.70 | [gemini-3.5-flash-lite] RSIが70を超えて買われすぎ領域に近づいていますが、トレンドは継続中で含み損も僅少なためHOLDします。 |
| 12/09 22:36 | 🟢 BUY | 8,019,774 | 59.18 | 49,233.82 | 0.75 | [gemini-3.5-flash-lite] SMA5 > SMA20で上向きのモメンタムがあり、RSIも過熱圏手前で健全な上昇傾向。 |
| 12/09 22:31 | ⚪ HOLD | 8,023,469 | 0.00 | 49,316.02 | 0.80 | [gemini-3.5-flash-lite] RSI14が73.75と買われすぎ領域に達しており、追随買いにはリスクが高いため今回は見送り。 |
| 12/09 22:26 | ⚪ HOLD | 8,012,003 | 0.00 | 49,316.02 | 0.65 | [gemini-3.5-flash] SMA5がSMA20を上回る上昇過熱中だが、RSI14が70.83と買われ過ぎ領域にあるため押し目を待ちます。 |
| 12/09 22:21 | ⚪ HOLD | 7,995,352 | 0.00 | 49,316.02 | 0.65 | [gemini-3.5-flash-lite] 直近でSMA5を下回りモメンタムが弱まっているため、新規買いは見送り様子見。 |
| 12/09 22:15 | ⚪ HOLD | 7,983,117 | 0.00 | 49,316.02 | 0.60 | [gemini-3.5-flash-lite] SMA5はSMA5上だが直近ローソク足で勢いが弱まっており、押し目か転換点か様子見とする。 |
| 12/09 22:10 | ⚪ HOLD | 7,996,558 | 0.00 | 49,316.02 | 0.65 | [gemini-3.5-flash-lite] SMA5は上向きだが直近足で下落（-0.5%）しRSIが68.87とやや高いため、新規買いを控え様子見します。 |
| 12/09 22:08 | ⚪ HOLD | 8,029,341 | 0.00 | 49,316.02 | 0.85 | [gemini-3.5-flash-lite] RSIが84.13と買われ過ぎ水準にあり、高値圏での過熱感が強いため新規のBUYは見送りHOLDとします。 |
| 12/09 22:02 | ⚪ HOLD | 8,010,334 | 0.00 | 49,316.02 | 0.85 | [gemini-3.5-flash-lite] RSIが82.46と買われすぎの水準に達しているため、追随買いは見送り様子見します。 |
| 12/09 21:56 | 🔴 SELL | 8,002,630 | 59.25 | 49,316.02 | 0.85 | [gemini-3.5-flash] 含み益+0.59%を達成し、RSI14が82.4と買われ過ぎ水準に達したため利益確定の売却を行います。 |
| 12/09 21:55 | ⚪ HOLD | 7,982,254 | 0.00 | 49,250.44 | 0.70 | [gemini-3.5-flash-lite] RSIが79.6と買われ過ぎ圏ですが、利益率が0.285%とまだ目標の0.5%未満のためポジションを維持します。 |
| 12/09 21:49 | ⚪ HOLD | 7,993,399 | 0.00 | 49,323.05 | 0.75 | [gemini-3.5-flash-lite] RSIが83.22と過熱圏に達していますが、未実現利益率がまだ0.5%未満のため利食い条件には至らずホールドします。 |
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
