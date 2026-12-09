# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 22:28:52 JST` / 状態更新: `2026-12-09 22:26:29 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,316.02 円** |
| **損益（初期 50,000 円比）** | 📉 **-683.98 円（-1.37%）** |
| **最新 BTC/JPY 価格** | 8,007,937 円 |
| **現金残高（JPY）** | 49,316.02 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 20 / 20 / 272（監視ログ 4874 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 22:26 | ⚪ HOLD | 8,012,003 | 0.00 | 49,316.02 | 0.65 | [gemini-3.5-flash] SMA5がSMA20を上回る上昇過熱中だが、RSI14が70.83と買われ過ぎ領域にあるため押し目を待ちます。 |
| 12/09 22:21 | ⚪ HOLD | 7,995,352 | 0.00 | 49,316.02 | 0.65 | [gemini-3.5-flash-lite] 直近でSMA5を下回りモメンタムが弱まっているため、新規買いは見送り様子見。 |
| 12/09 22:15 | ⚪ HOLD | 7,983,117 | 0.00 | 49,316.02 | 0.60 | [gemini-3.5-flash-lite] SMA5はSMA5上だが直近ローソク足で勢いが弱まっており、押し目か転換点か様子見とする。 |
| 12/09 22:10 | ⚪ HOLD | 7,996,558 | 0.00 | 49,316.02 | 0.65 | [gemini-3.5-flash-lite] SMA5は上向きだが直近足で下落（-0.5%）しRSIが68.87とやや高いため、新規買いを控え様子見します。 |
| 12/09 22:08 | ⚪ HOLD | 8,029,341 | 0.00 | 49,316.02 | 0.85 | [gemini-3.5-flash-lite] RSIが84.13と買われ過ぎ水準にあり、高値圏での過熱感が強いため新規のBUYは見送りHOLDとします。 |
| 12/09 22:02 | ⚪ HOLD | 8,010,334 | 0.00 | 49,316.02 | 0.85 | [gemini-3.5-flash-lite] RSIが82.46と買われすぎの水準に達しているため、追随買いは見送り様子見します。 |
| 12/09 21:56 | 🔴 SELL | 8,002,630 | 59.25 | 49,316.02 | 0.85 | [gemini-3.5-flash] 含み益+0.59%を達成し、RSI14が82.4と買われ過ぎ水準に達したため利益確定の売却を行います。 |
| 12/09 21:55 | ⚪ HOLD | 7,982,254 | 0.00 | 49,250.44 | 0.70 | [gemini-3.5-flash-lite] RSIが79.6と買われ過ぎ圏ですが、利益率が0.285%とまだ目標の0.5%未満のためポジションを維持します。 |
| 12/09 21:49 | ⚪ HOLD | 7,993,399 | 0.00 | 49,323.05 | 0.75 | [gemini-3.5-flash-lite] RSIが83.22と過熱圏に達していますが、未実現利益率がまだ0.5%未満のため利食い条件には至らずホールドします。 |
| 12/09 21:48 | 🟢 BUY | 7,949,988 | 58.93 | 49,018.33 | 0.78 | [gemini-3.5-flash] SMA5>SMA20の上昇トレンド継続中。一時的な押し目形成かつRSI70未満のため新規買いエントリー。 |
| 12/09 21:45 | ⚪ HOLD | 7,972,186 | 0.00 | 49,109.41 | 0.85 | [gemini-3.5-flash-lite] RSIが80.78と買われすぎ水準にあり、高値圏でモメンタムが低下しているため新規の買いは見送り様子見。 |
| 12/09 21:39 | ⚪ HOLD | 7,968,883 | 0.00 | 49,109.41 | 0.85 | [gemini-3.5-flash-lite] RSIが81.08と買われすぎ水準に達しているため、新規の買いは見送り様子見とします。 |
| 12/09 21:38 | ⚪ HOLD | 7,942,664 | 0.00 | 49,109.41 | 0.80 | [gemini-3.5-flash-lite] RSI14が78.1と買われ過ぎ水準に達しており、高値掴みを避けるため今回はHOLDとします。 |
| 12/09 21:33 | 🔴 SELL | 7,907,000 | 59.00 | 49,109.41 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.63%に達し、RSIが73.14と買われすぎ水準にあるため、利益確定売りに動きます。 |
| 12/09 21:30 | ⚪ HOLD | 7,884,060 | 0.00 | 49,025.91 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSIが買われ過ぎ水準に近づいているもののトレンドは継続中のためHOLDします。 |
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
