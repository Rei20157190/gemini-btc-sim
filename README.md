# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 00:15:03 JST` / 状態更新: `2026-12-10 00:13:57 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,080.19 円** |
| **損益（初期 50,000 円比）** | 📉 **-919.81 円（-1.84%）** |
| **最新 BTC/JPY 価格** | 8,150,907 円 |
| **現金残高（JPY）** | 49,080.19 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 22 / 22 / 305（監視ログ 5296 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 00:13 | ⚪ HOLD | 8,134,211 | 0.00 | 49,080.19 | 0.60 | [gemini-3.5-flash-lite] 直近の足で価格が下落しSMA5を下回っているため、様子見としてHOLDを選択します。 |
| 12/10 00:10 | ⚪ HOLD | 8,148,534 | 0.00 | 49,080.19 | 0.72 | [gemini-4-hydrogen] SMA5はSMA20を上回るがRSI14が70.57と過熱圏で、価格もSMA5を下回り調整中のため押し目を待つ。 |
| 12/10 00:09 | ⚪ HOLD | 8,174,210 | 0.00 | 49,080.19 | 0.72 | [gemini-4-hydrogen] SMA5>SMA20で上昇基調だが、RSI14が74.5と買われ過ぎ水準かつ直近高値圏のため押し目待ちでHOLD。 |
| 12/10 00:08 | ⚪ HOLD | 8,149,081 | 0.00 | 49,080.19 | 0.70 | [gemini-3.5-flash] SMA5>SMA20の強気傾向ですが、RSI14が72.04と70を超えて過熱気味のため、過熱感の緩和を待つべくHOLDとします。 |
| 12/10 00:06 | ⚪ HOLD | 8,171,159 | 0.00 | 49,080.19 | 0.72 | [gemini-4-hydrogen] SMA5>SMA20で上昇基調だがRSI14が74.22と買われ過ぎ水準のため、高値掴みを避け押し目を待つ。 |
| 12/10 00:04 | ⚪ HOLD | 8,146,234 | 0.00 | 49,080.19 | 0.80 | [gemini-3.5-flash-lite] RSIが73.19と買われ過ぎ領域にあるため、新規の買いは見送り様子見とします。 |
| 12/10 00:01 | ⚪ HOLD | 8,140,002 | 0.00 | 49,080.19 | 0.72 | [gemini-4-hydrogen] SMA5>SMA20だがRSI14が71.47と過熱圏で、直近2本が陰線となりSMA5をわずかに下抜けているため押し目待ちでHOLD。 |
| 12/10 00:01 | ⚪ HOLD | 8,161,924 | 0.00 | 49,080.19 | 0.80 | [gemini-3.5-flash-lite] RSI14が76.25と買われすぎ水準に達しているため、新規の買いは見送り様子見とする。 |
| 12/09 23:59 | ⚪ HOLD | 8,151,139 | 0.00 | 49,080.19 | 0.80 | [gemini-3.5-flash-lite] RSIが74.67と買われすぎ水準にあり、直近ローソク足も陰線で勢いが弱まっているため新規買いは様子見。 |
| 12/09 23:56 | ⚪ HOLD | 8,154,211 | 0.00 | 49,080.19 | 0.80 | [gemini-3.5-flash-lite] RSIが75.5と買われすぎ水準に達しており、直近ローソク足も下落しているため新規買いは控え様子見とする。 |
| 12/09 23:54 | ⚪ HOLD | 8,179,568 | 0.00 | 49,080.19 | 0.78 | [gemini-4-hydrogen] SMA5>SMA20で上昇基調だがRSI14が83.23と過熱圏のため高値掴みを避け押し目を待つ。 |
| 12/09 23:52 | ⚪ HOLD | 8,158,856 | 0.00 | 49,080.19 | 0.72 | [gemini-4-hydrogen] 上昇トレンドだがRSI14が82.05と過熱水準（70超）で高値圏のため、押し目待ちでHOLD。 |
| 12/09 23:50 | ⚪ HOLD | 8,137,696 | 0.00 | 49,080.19 | 0.78 | [gemini-4-hydrogen] SMA5>SMA20で上昇基調だが、急騰によりRSI14が79.81と過熱圏のため高値掴みを避け押し目待ち。 |
| 12/09 23:48 | ⚪ HOLD | 8,114,177 | 0.00 | 49,080.19 | 0.75 | [gemini-4-hydrogen] SMA5>SMA20で上昇基調だが、RSI14が78.57と過熱圏かつ直近4本で1.5%超急騰しており、押し目待ちでHOLD。 |
| 12/09 23:46 | ⚪ HOLD | 8,091,305 | 0.00 | 49,080.19 | 0.80 | [gemini-3.5-flash-lite] RSI14が72.82と買われすぎ水準に達しており、直近ローソク足も下落しているため新規買いを見送る。 |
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
