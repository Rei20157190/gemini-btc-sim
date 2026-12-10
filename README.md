# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 14:29:44 JST` / 状態更新: `2026-12-10 14:26:56 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,601.15 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,398.85 円（-6.80%）** |
| **最新 BTC/JPY 価格** | 7,848,558 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593957 BTC |
| **平均取得単価** | 7,861,004 円 |
| **損切り / 利確ライン** | 7,818,000 円 / 7,910,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 43 / 42 / 594（監視ログ 10012 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 14:26 | 🟢 BUY | 7,851,571 | 56.03 | 46,625.62 | 0.72 | [gemini-3.5-flash-lite] 1hは下落トレンドだが5分足RSIが34.48と売られ過ぎでボリンジャーバンド下限付近にあり逆張り反転の好機と判断。 |
| 12/10 14:25 | ⚪ HOLD | 7,870,722 | 0.00 | 46,690.96 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、マクロの弱気ニュースが重なっているため、新規買いは見送り様子見。 |
| 12/10 14:22 | ⚪ HOLD | 7,860,660 | 0.00 | 46,690.96 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、マクロの悪材料や低ボリュームも考慮し、慎重に様子見します。 |
| 12/10 14:18 | ⚪ HOLD | 7,872,176 | 0.00 | 46,690.96 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンドかつボリュームが低いため、現金保有を維持して様子見。 |
| 12/10 14:15 | ⚪ HOLD | 7,862,936 | 0.00 | 46,690.96 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントRENDで下落基調、直近ニュースも重く、積極的な買いの条件を満たさないためHOLD。 |
| 12/10 14:13 | ⚪ HOLD | 7,861,021 | 0.00 | 46,690.96 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で5分足も下落優勢。ボリンジャーバンド下限付近だが明確な反転確認が取れないため様子見。 |
| 12/10 14:10 | ⚪ HOLD | 7,861,040 | 0.00 | 46,690.96 | 0.65 | [再エントリー待機(189s/300s)] [gemini-3.5-flash-lite] 1hは下降トレンドだが5分足でRSIが35以下かつボリンジャー下限割れによる売られ過ぎの短期リバーサルを狙う。 |
| 12/10 14:07 | 🔴 SELL | 7,873,851 | 56.10 | 46,690.96 | 0.75 | [gemini-3.5-flash-lite] 1h足が下落トレンド中で、5分足のSMA5<SMA20かつ直近の下落モメンタム悪化により保有BTCを売り清算 |
| 12/10 14:04 | ⚪ HOLD | 7,859,632 | 0.00 | 46,722.01 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で下落圧力はあるが、RSI低下とMACDヒストグラムのプラス維持から直近の損切り条件には達していないため保持。 |
| 12/10 14:01 | ⚪ HOLD | 7,870,001 | 0.00 | 46,724.19 | 0.70 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中だが、5分足ボリンジャー下限付近で推移。含み損益が小さく様子見。 |
| 12/10 13:58 | ⚪ HOLD | 7,880,320 | 0.00 | 46,787.65 | 0.65 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中で含み損も僅かなため、現状はポジションを維持して様子見する。 |
| 12/10 13:55 | ⚪ HOLD | 7,891,361 | 0.00 | 46,855.59 | 0.60 | [gemini-3.5-flash-lite] 1時間足はDOWNTRENDで利益率はまだ0.11%のため、利益確定条件を満たさずポジションを維持。 |
| 12/10 13:52 | ⚪ HOLD | 7,892,652 | 0.00 | 46,858.67 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドで、米CPI発表やFRB利上げ等の悪材料ニュースがあるため、含み益微小ながら様子見（HOLD）とする。 |
| 12/10 13:49 | ⚪ HOLD | 7,891,360 | 0.00 | 46,868.34 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中であり、利益率がまだ条件に達していないためポジションを保持します。 |
| 12/10 13:45 | ⚪ HOLD | 7,893,424 | 0.00 | 46,859.35 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中だが含み益が0.135%と小さく、利益確定・損切り条件を満たさないためHOLDする。 |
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
