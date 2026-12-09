# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 12:58:47 JST` / 状態更新: `2026-12-09 12:55:53 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,321.83 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,678.17 円（-3.36%）** |
| **最新 BTC/JPY 価格** | 7,637,434 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00632941 BTC |
| **平均取得単価** | 7,635,054 円 |
| **損切り / 利確ライン** | 7,546,000 円 / 7,700,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 14 / 13 / 157（監視ログ 2900 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 12:55 | 🟢 BUY | 7,625,892 | 57.99 | 48,244.04 | 0.80 | [gemini-3.5-flash-lite] SMA5 > SMA20で上昇モメンタムが強く、RSIも適正水準のため買いエントリー。 |
| 12/09 12:55 | 🔴 SELL | 7,614,503 | 58.06 | 48,325.40 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.83%に達し、SMA5 > SMA20の強力な上昇トレンド継続中のため利食い売りを実行。 |
| 12/09 12:51 | ⚪ HOLD | 7,598,176 | 0.00 | 48,279.72 | 0.65 | [gemini-3.5-flash-lite] 含み益は0.315%で、利益確定ライン(0.5%)に達しておらず、SMA5>SMA20で上昇モメンタム継続中のためホールド。 |
| 12/09 12:45 | ⚪ HOLD | 7,590,828 | 0.00 | 48,252.62 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、SMA5がSMA20を下回っているため、様子見を継続する。 |
| 12/09 12:39 | ⚪ HOLD | 7,590,000 | 0.00 | 48,236.58 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満で、SMA5がSMA20の下にあるため、利確条件を満たしておらずHOLDとします。 |
| 12/09 12:36 | ⚪ HOLD | 7,564,783 | 0.00 | 48,049.63 | 0.60 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5がSMA20を下回るため様子見継続 |
| 12/09 12:30 | ⚪ HOLD | 7,547,131 | 0.00 | 47,968.76 | 0.55 | [gemini-3.5-flash-lite] 含み損が続いていますが、RSIは売られ過ぎ圏にあり下落の勢いが弱まっているため、様子見を継続します。 |
| 12/09 12:26 | ⚪ HOLD | 7,550,565 | 0.00 | 47,988.21 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ圏に接近していますが、下落トレンドが継続中のため様子見とします。 |
| 12/09 12:21 | ⚪ HOLD | 7,575,758 | 0.00 | 48,182.10 | 0.60 | [gemini-3.5-flash-lite] 含み益が小さくモメンタムが明確に加速していないため、現時点ではポジションを維持して様子見する。 |
| 12/09 12:15 | ⚪ HOLD | 7,580,000 | 0.00 | 48,193.21 | 0.70 | [gemini-3.5-flash-lite] 保有中で利益率が0.5%未満、かつモメンタムが明確に強まったり弱まったりしていないためHOLD。 |
| 12/09 12:11 | 🟢 BUY | 7,565,253 | 57.75 | 48,060.91 | 0.72 | [gemini-3.5-flash-lite] RSIが33.78と売られ過ぎ圏にあり、下値での底固めと反発の兆候を狙って新規買いを行います。 |
| 12/09 12:06 | 🔴 SELL | 7,559,463 | 57.82 | 48,128.31 | 0.80 | [gemini-3.5-flash-lite] 含み損が拡大し、SMA5 < SMA20かつ下降トレンド継続のため損切りを実行します。 |
| 12/09 12:01 | ⚪ HOLD | 7,573,203 | 0.00 | 48,248.93 | 0.60 | [gemini-3.5-flash-lite] RSIは35.9で売られ過ぎ圏ですが、SMA5<SMA20で下降トレンド中のため様子見とします。 |
| 12/09 11:58 | ⚪ HOLD | 7,574,241 | 0.00 | 48,283.78 | 0.60 | [gemini-3.5-flash-lite] 含み損が-0.54%であり、トレンドは下降気味だがRSI14が36.01と売られ過ぎ圏に近く、ストップロス到達まで様子見します。 |
| 12/09 11:53 | ⚪ HOLD | 7,591,977 | 0.00 | 48,396.90 | 0.65 | [gemini-3.5-flash-lite] SMA5はSMA20を下回る下降トレンド中ですが、RSIが約40で持ち直しの兆しもあり、損切ライン手前で様子見します。 |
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
