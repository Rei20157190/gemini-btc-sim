# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 00:59:39 JST` / 状態更新: `2026-12-10 00:59:32 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,224.19 円** |
| **損益（初期 50,000 円比）** | 📉 **-775.81 円（-1.55%）** |
| **最新 BTC/JPY 価格** | 8,146,482 円 |
| **現金残高（JPY）** | 49,224.19 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 23 / 23 / 318（監視ログ 5529 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 00:59 | ⚪ HOLD | 8,146,482 | 0.00 | 49,224.19 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足MACDヒストグラムがマイナスかつ出来高が低調なため様子見。 |
| 12/10 00:56 | ⚪ HOLD | 8,154,003 | 0.00 | 49,224.19 | 0.65 | [gemini-3.5-flash-lite] 1時間足上昇トレンドだが5分足MACDヒストグラムがマイナスかつ出来高が低いため、エントリーを控え様子見。 |
| 12/10 00:52 | ⚪ HOLD | 8,161,273 | 0.00 | 49,224.19 | 0.65 | [gemini-3.5-flash] 1時間足は上昇トレンドだがRSIが78.17と高値警戒感あり。5分足MACD陰転かつ出来高比率も0.37と低いため押し目反転確認まで静観。 |
| 12/10 00:48 | ⚪ HOLD | 8,158,163 | 0.00 | 49,224.19 | 0.60 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが5分足MACDヒストグラムがマイナスで勢いが弱く、出来高も低いため様子見。 |
| 12/10 00:45 | ⚪ HOLD | 8,161,739 | 0.00 | 49,224.19 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが5分足MACDヒストグラムがマイナスでモメンタムが弱いため様子見します |
| 12/10 00:42 | ⚪ HOLD | 8,168,434 | 0.00 | 49,224.19 | 0.60 | [gemini-3.5-flash-lite] RSI14が67.86と買われすぎ水準に近く、直近の足が弱含んでいるため、新規買いは見送り様子見とする。 |
| 12/10 00:39 | ⚪ HOLD | 8,188,341 | 0.00 | 49,224.19 | 0.80 | [gemini-3.5-flash-lite] RSI14が71.58と買われすぎ領域に達しているため、新規の買いは見送り様子見とする。 |
| 12/10 00:36 | 🔴 SELL | 8,182,141 | 59.14 | 49,224.19 | 0.85 | [gemini-3.5-flash-lite] RSIが71.47と買われすぎゾーンにあり、利益率が約0.48%と目標に近づいたため利益確定売りを実行。 |
| 12/10 00:34 | ⚪ HOLD | 8,154,211 | 0.00 | 49,127.75 | 0.72 | [gemini-4-hydrogen] 含み益0.07%と目標未達でSMA5>SMA20の上昇基調を維持しているため、現状のSL/TPで様子見。 |
| 12/10 00:31 | ⚪ HOLD | 8,175,381 | 0.00 | 49,218.19 | 0.70 | [gemini-3.5-flash-lite] RSIが70を超えて買われ過ぎ圏に近づいているが、含み益はまだ0.5%未満でSMA5>SMA20のトレンド継続中のためHOLD。 |
| 12/10 00:27 | ⚪ HOLD | 8,171,053 | 0.00 | 49,222.00 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSIが約69.6と高水準ですが上昇トレンド継続中のため様子見とします。 |
| 12/10 00:22 | ⚪ HOLD | 8,163,067 | 0.00 | 49,175.32 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSIが68.75とやや高めだがSMA5>SMA20のトレンド継続中のため様子見 |
| 12/10 00:20 | 🟢 BUY | 8,138,638 | 58.90 | 49,004.52 | 0.70 | [gemini-3.5-flash] SMA5>SMA20で上昇トレンド維持、RSI14は65.47と70未満のため短期的押し目買いエントリー。 |
| 12/10 00:18 | ⚪ HOLD | 8,114,906 | 0.00 | 49,080.19 | 0.60 | [gemini-3.5-flash-lite] SMA5はSMA20を上回るが直近ローソク足で下落しておりモメンタムが低下しているため様子見。 |
| 12/10 00:15 | ⚪ HOLD | 8,145,444 | 0.00 | 49,080.19 | 0.65 | [gemini-3.5-flash-lite] SMA5は上向きだが、RSIが67.7と高く直近足も微減のため、新規買いは見送り様子見。 |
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
