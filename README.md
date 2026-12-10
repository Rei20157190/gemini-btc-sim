# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 15:29:53 JST` / 状態更新: `2026-12-10 15:28:32 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,631.90 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,368.10 円（-6.74%）** |
| **最新 BTC/JPY 価格** | 7,851,785 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593957 BTC |
| **平均取得単価** | 7,861,004 円 |
| **損切り / 利確ライン** | 7,800,000 円 / 7,890,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 43 / 42 / 614（監視ログ 10351 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 15:28 | ⚪ HOLD | 7,852,680 | 0.00 | 46,625.62 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で利益確定条件を満たさず、明確なトレンド崩壊もないためホールド。 |
| 12/10 15:25 | ⚪ HOLD | 7,850,001 | 0.00 | 46,625.62 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中ですが、含み損が浅く、5分足のSMA5<SMA20かつモメンタムも弱いため様子見します。 |
| 12/10 15:22 | ⚪ HOLD | 7,855,314 | 0.00 | 46,676.35 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンドですが、5分足は中立近辺で推移しており明確なトレンド崩壊や利確条件を満たさないため様子見。 |
| 12/10 15:19 | ⚪ HOLD | 7,857,024 | 0.00 | 46,673.08 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中ですが、含み損が浅くモメンタムやRSIに明確な崩れがないため現状維持します。 |
| 12/10 15:15 | ⚪ HOLD | 7,850,863 | 0.00 | 46,617.82 | 0.60 | [gemini-3.5-flash-lite] 1h足はダウントレンド継続中で含み損も軽微なため、明確な利確・損切条件を満たさず今回はホールド。 |
| 12/10 15:13 | ⚪ HOLD | 7,838,566 | 0.00 | 46,556.69 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンドで、5分足もSMA5<SMA20かつ直近ローソク足で下落しているため、様子見を継続。 |
| 12/10 15:10 | ⚪ HOLD | 7,854,896 | 0.00 | 46,632.28 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、含み損小幅のため、現状は様子見を継続します。 |
| 12/10 15:07 | ⚪ HOLD | 7,861,290 | 0.00 | 46,684.25 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドで利益確定条件の閾値（0.5%）に未達のため保有を継続します。 |
| 12/10 15:04 | ⚪ HOLD | 7,865,945 | 0.00 | 46,721.08 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンド中で利益率が0.5%未満、モメンタムも不十分なため現状維持とします。 |
| 12/10 15:01 | ⚪ HOLD | 7,854,319 | 0.00 | 46,678.47 | 0.60 | [gemini-3.5-flash-lite] 1h足がダウントREND中で、含み損も僅少のため、一旦HOLDして様子見。 |
| 12/10 14:58 | ⚪ HOLD | 7,838,422 | 0.00 | 46,553.18 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中で、5分足もSMA5<SMA20かつMACDヒストグラムがマイナス。含み損は僅少のため一旦様子見。 |
| 12/10 14:55 | ⚪ HOLD | 7,850,000 | 0.00 | 46,622.89 | 0.60 | [gemini-3.5-flash-lite] 1時間足はDOWNTRENDであり、含み損小で明確なトレンド崩壊や利確条件を満たさないため様子見。 |
| 12/10 14:52 | ⚪ HOLD | 7,843,289 | 0.00 | 46,568.40 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントトレンド中だが損益率が目標に達しておらず、トレンドブレイク条件も満たさないためHOLD。 |
| 12/10 14:49 | ⚪ HOLD | 7,828,759 | 0.00 | 46,556.28 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンド、5分足は下位バンド付近で推移。含み損はあるが明確なトレンド崩壊シグナルではないため様子見。 |
| 12/10 14:45 | ⚪ HOLD | 7,826,933 | 0.00 | 46,530.82 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足はRSI(28.48)とボリンジャーバンド下限付近で売られ過ぎ。現在の含み損(-0.43%)の損切条件を満たしていないためHOLD。 |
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
