# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 00:29:42 JST` / 状態更新: `2026-12-10 00:27:05 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,183.06 円** |
| **損益（初期 50,000 円比）** | 📉 **-816.94 円（-1.63%）** |
| **最新 BTC/JPY 価格** | 8,164,211 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00602328 BTC |
| **平均取得単価** | 8,148,416 円 |
| **損切り / 利確ライン** | 8,070,000 円 / 8,225,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 23 / 22 / 309（監視ログ 5369 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 00:27 | ⚪ HOLD | 8,171,053 | 0.00 | 49,222.00 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSIが約69.6と高水準ですが上昇トレンド継続中のため様子見とします。 |
| 12/10 00:22 | ⚪ HOLD | 8,163,067 | 0.00 | 49,175.32 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSIが68.75とやや高めだがSMA5>SMA20のトレンド継続中のため様子見 |
| 12/10 00:20 | 🟢 BUY | 8,138,638 | 58.90 | 49,004.52 | 0.70 | [gemini-3.5-flash] SMA5>SMA20で上昇トレンド維持、RSI14は65.47と70未満のため短期的押し目買いエントリー。 |
| 12/10 00:18 | ⚪ HOLD | 8,114,906 | 0.00 | 49,080.19 | 0.60 | [gemini-3.5-flash-lite] SMA5はSMA20を上回るが直近ローソク足で下落しておりモメンタムが低下しているため様子見。 |
| 12/10 00:15 | ⚪ HOLD | 8,145,444 | 0.00 | 49,080.19 | 0.65 | [gemini-3.5-flash-lite] SMA5は上向きだが、RSIが67.7と高く直近足も微減のため、新規買いは見送り様子見。 |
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
