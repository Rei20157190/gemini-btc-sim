# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 03:58:41 JST` / 状態更新: `2026-12-09 03:56:40 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,187.07 円** |
| **損益（初期 50,000 円比）** | 📉 **-812.93 円（-1.63%）** |
| **最新 BTC/JPY 価格** | 7,656,713 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00643011 BTC |
| **平均取得単価** | 7,658,420 円 |
| **損切り / 利確ライン** | 7,575,000 円 / 7,720,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 8 / 7 / 54（監視ログ 1003 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 03:56 | ⚪ HOLD | 7,655,035 | 0.00 | 49,215.52 | 0.70 | [gemini-3.5-flash-lite] RSIが70を超え買われ過ぎ圏ですが、上昇トレンド中で含み益も軽微なため様子見。 |
| 12/09 03:51 | ⚪ HOLD | 7,645,554 | 0.00 | 49,134.88 | 0.65 | [gemini-3.5-flash-lite] 含み損がわずかに残るが、SMA5 > SMA20のトレンドは維持されており、利益確定または損切りの条件に達していないためホールドする。 |
| 12/09 03:45 | 🟢 BUY | 7,649,230 | 59.09 | 49,161.75 | 0.75 | [gemini-3.5-flash-lite] SMA5 > SMA20で上昇モメンタムがあり、RSIは70未満のため押し目買いと判断。 |
| 12/09 03:41 | 🔴 SELL | 7,641,504 | 59.16 | 49,244.51 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.5%を超え、RSIが68.5と高水準に達したため、利益を確定します。 |
| 12/09 03:36 | 🟢 BUY | 7,631,656 | 59.16 | 49,214.43 | 0.75 | [gemini-3.5-flash-lite] SMA5>SMA20で上昇モメンタムがあり、RSI14も70未満で余地があるためBUY。 |
| 12/09 03:31 | ⚪ HOLD | 7,619,341 | 0.00 | 49,299.32 | 0.65 | [gemini-3.5-flash-lite] SMA5は上向きだが直近でわずかに下落傾向であり、RSIがやや高めのため様子見とする。 |
| 12/09 03:26 | ⚪ HOLD | 7,620,000 | 0.00 | 49,299.32 | 0.60 | [gemini-3.5-flash-lite] SMA5はSMA20の上にあるものの直近ローソク足で上昇が鈍化しており、RSI14も65付近で過熱気味のため様子見。 |
| 12/09 03:21 | ⚪ HOLD | 7,607,023 | 0.00 | 49,299.32 | 0.65 | [gemini-3.5-flash-lite] SMA5はSMA20を上回る上昇トレンドですが直近足でローソク足の勢いが弱まっており、押し目買いのタイミングを待ちます。 |
| 12/09 03:16 | 🔴 SELL | 7,630,119 | 59.23 | 49,299.32 | 0.85 | [gemini-3.5-flash-lite] 含み益が1.29%に達し、RSIが69.34と高水準でモメンタムが鈍化傾向にあるため、利益確定売りの実行. |
| 12/09 02:56 | ⚪ HOLD | 7,528,784 | 0.00 | 48,660.30 | 0.65 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5とSMA20の上昇トレンドが継続しているため様子見。 |
| 12/09 02:51 | ⚪ HOLD | 7,522,145 | 0.00 | 48,635.88 | 0.65 | [gemini-3.5-flash-lite] 含み損が浅く、SMA5がSMA20を上回っているためトレンド継続を期待し様子見。 |
| 12/09 02:45 | ⚪ HOLD | 7,526,321 | 0.00 | 48,660.08 | 0.60 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5がSMA20を上回っているためトレンド継続を期待してホールドします。 |
| 12/09 02:41 | ⚪ HOLD | 7,540,906 | 0.00 | 48,764.80 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、SMA5>SMA20のトレンドは継続しているためホールドして利益拡大を狙います。 |
| 12/09 02:39 | ⚪ HOLD | 7,565,578 | 0.00 | 48,904.99 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSI14が66.89と上昇トレンドを継続しているため、利益確定を待機します。 |
| 12/09 02:36 | ⚪ HOLD | 7,541,897 | 0.00 | 48,775.58 | 0.70 | [gemini-3.5-flash-lite] SMA5がSMA20を上回り上昇トレンド継続中ですが、利益率がまだターゲットに達していないため保持します。 |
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
