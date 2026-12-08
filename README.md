# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 02:44:13 JST` / 状態更新: `2026-12-09 02:41:09 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,705.57 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,294.43 円（-2.59%）** |
| **最新 BTC/JPY 価格** | 7,535,222 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00646891 BTC |
| **平均取得単価** | 7,534,479 円 |
| **損切り / 利確ライン** | 7,450,000 円 / 7,600,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 6 / 5 / 46（監視ログ 794 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 02:41 | ⚪ HOLD | 7,540,906 | 0.00 | 48,764.80 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、SMA5>SMA20のトレンドは継続しているためホールドして利益拡大を狙います。 |
| 12/09 02:39 | ⚪ HOLD | 7,565,578 | 0.00 | 48,904.99 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSI14が66.89と上昇トレンドを継続しているため、利益確定を待機します。 |
| 12/09 02:36 | ⚪ HOLD | 7,541,897 | 0.00 | 48,775.58 | 0.70 | [gemini-3.5-flash-lite] SMA5がSMA20を上回り上昇トレンド継続中ですが、利益率がまだターゲットに達していないため保持します。 |
| 12/09 02:31 | 🟢 BUY | 7,525,438 | 58.49 | 48,669.59 | 0.75 | [gemini-3.5-flash-lite] SMA5がSMA20を上回り上昇モメンタムが継続中。RSIも過熱圏手前で新規買いシグナルと判断。 |
| 12/09 02:27 | 🔴 SELL | 7,499,101 | 58.56 | 48,739.89 | 1.00 | [自動利確] 売気配(7500601円) >= 利確ライン(7500000円) |
| 12/09 02:23 | ⚪ HOLD | 7,473,565 | 0.00 | 48,667.64 | 0.65 | [gemini-3.5-flash-lite] 含み益が条件の0.5%未満であり、SMA5>SMA20で上昇トレンド継続中のためポジションを維持します。 |
| 12/09 02:16 | ⚪ HOLD | 7,454,050 | 0.00 | 48,500.09 | 0.60 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5がSMA20の下方にあり、トレンド明確化を待つためHOLD。 |
| 12/09 02:11 | ⚪ HOLD | 7,455,151 | 0.00 | 48,510.35 | 0.60 | [gemini-3.5-flash-lite] BTC保有中で損益率が微小なマイナス。SMA5>SMA20に回復しつつあるため、利益圏への浮上を待つ。 |
| 12/09 02:06 | ⚪ HOLD | 7,440,217 | 0.00 | 48,415.28 | 0.60 | [gemini-3.5-flash-lite] RSIが売られすぎ圏近辺で推移しているが、トレンドは依然弱く含み損中のためホールドして様子を見る。 |
| 12/09 02:01 | ⚪ HOLD | 7,446,456 | 0.00 | 48,455.87 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、RSIが約38と売られ過ぎ圏にあり、SMA5がSMA20を下回る下降トレンド中なため様子見。 |
| 12/09 01:56 | ⚪ HOLD | 7,442,075 | 0.00 | 48,429.04 | 0.65 | [gemini-3.5-flash-lite] 含み損中で、SMA5 < SMA20かつRSI低下中ですが、RSIが売られ過ぎ圏に近いため損切りせず状況を注視します。 |
| 12/09 01:51 | ⚪ HOLD | 7,468,000 | 0.00 | 48,584.78 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満で勢いがやや弱まっているため、様子見を継続します。 |
| 12/09 01:46 | ⚪ HOLD | 7,469,999 | 0.00 | 48,581.77 | 0.60 | [gemini-3.5-flash-lite] 保有中で利益率が0.5%未満、かつSMA5<SMA20でトレンドが弱いためHOLDして様子見します。 |
| 12/09 01:43 | ⚪ HOLD | 7,455,001 | 0.00 | 48,495.29 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準のまま小幅なもみ合いであり、明確な反発や下落トレンド進行が見られないため様子見。 |
| 12/09 01:38 | ⚪ HOLD | 7,444,306 | 0.00 | 48,448.89 | 0.60 | [gemini-3.5-flash-lite] 含み損が0.5%未満で、SMA5<SMA20の下降トレンドだがRSIが低下しており様子見。 |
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
