# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 01:58:49 JST` / 状態更新: `2026-12-09 01:56:57 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,424.35 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,575.65 円（-3.15%）** |
| **最新 BTC/JPY 価格** | 7,440,350 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00650724 BTC |
| **平均取得単価** | 7,459,739 円 |
| **損切り / 利確ライン** | 7,350,000 円 / 7,500,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 5 / 4 / 38（監視ログ 648 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 01:56 | ⚪ HOLD | 7,442,075 | 0.00 | 48,429.04 | 0.65 | [gemini-3.5-flash-lite] 含み損中で、SMA5 < SMA20かつRSI低下中ですが、RSIが売られ過ぎ圏に近いため損切りせず状況を注視します。 |
| 12/09 01:51 | ⚪ HOLD | 7,468,000 | 0.00 | 48,584.78 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満で勢いがやや弱まっているため、様子見を継続します。 |
| 12/09 01:46 | ⚪ HOLD | 7,469,999 | 0.00 | 48,581.77 | 0.60 | [gemini-3.5-flash-lite] 保有中で利益率が0.5%未満、かつSMA5<SMA20でトレンドが弱いためHOLDして様子見します。 |
| 12/09 01:43 | ⚪ HOLD | 7,455,001 | 0.00 | 48,495.29 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準のまま小幅なもみ合いであり、明確な反発や下落トレンド進行が見られないため様子見。 |
| 12/09 01:38 | ⚪ HOLD | 7,444,306 | 0.00 | 48,448.89 | 0.60 | [gemini-3.5-flash-lite] 含み損が0.5%未満で、SMA5<SMA20の下降トレンドだがRSIが低下しており様子見。 |
| 12/09 01:32 | ⚪ HOLD | 7,447,923 | 0.00 | 48,454.24 | 0.65 | [gemini-3.5-flash-lite] RSIが31.21と売られすぎ圏にあるが、SMA5<SMA20で下降トレンドのため様子見。 |
| 12/09 01:26 | ⚪ HOLD | 7,449,184 | 0.00 | 48,442.37 | 0.60 | [gemini-3.5-flash-lite] RSIは31.49と売られ過ぎ圏ですが、SMA5がSMA20を下回っており明確な反発確認まで様子見です。 |
| 12/09 01:20 | ⚪ HOLD | 7,450,000 | 0.00 | 48,446.08 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域ですが、SMA5がSMA20を下回っておりトレンド弱いため様子見します。 |
| 12/09 01:15 | ⚪ HOLD | 7,464,810 | 0.00 | 48,532.02 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ圏(34.54)から反発の兆しを見せているが、含み益がまだ0.068%で利益確定基準に達していないためホールドする。 |
| 12/09 01:14 | ⚪ HOLD | 7,455,067 | 0.00 | 48,500.33 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準ですが、SMA5<SMA20の下落トレンド中で利益が出ていないためHOLDします。 |
| 12/09 01:08 | ⚪ HOLD | 7,455,764 | 0.00 | 48,517.40 | 0.65 | [gemini-3.5-flash-lite] RSIが31.8と売られ過ぎ圏ですが、SMA5<SMA20で下落トレンド中のため、様子見を継続します。 |
| 12/09 01:05 | ⚪ HOLD | 7,425,027 | 0.00 | 48,313.28 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準ですが、SMA5がSMA20を大きく下回りトレンド悪化中のため様子見とします。 |
| 12/09 01:01 | 🟢 BUY | 7,450,787 | 58.25 | 48,458.80 | 0.78 | [gemini-3.5-flash-lite] RSI14が25.1と強い売られすぎ水準に達し、底固めからのリバウンド狙いで新規買い。 |
| 12/09 00:58 | 🔴 SELL | 7,470,506 | 58.32 | 48,542.32 | 0.85 | [gemini-3.5-flash-lite] SMA5 < SMA20でトレンド崩れ、RSIは低下中で含み損が拡大しているため、これ以上の損失拡大を防ぐために損切りを実行します。 |
| 12/09 00:56 | ⚪ HOLD | 7,496,762 | 0.00 | 48,771.46 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準にあるが、SMA5<SMA20の下落トレンド継続中のため様子見。 |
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
