# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 19:15:10 JST` / 状態更新: `2026-12-10 19:13:53 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **45,766.85 円** |
| **損益（初期 50,000 円比）** | 📉 **-4,233.15 円（-8.47%）** |
| **最新 BTC/JPY 価格** | 7,707,425 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593858 BTC |
| **平均取得単価** | 7,704,671 円 |
| **損切り / 利確ライン** | 7,628,000 円 / 7,820,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 48 / 47 / 683（監視ログ 11604 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 19:13 | ⚪ HOLD | 7,708,455 | 0.00 | 45,766.85 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中ですが未だ含み益が僅少であり、モメンタムも明確に崩れていないため保有を継続します。 |
| 12/10 19:10 | ⚪ HOLD | 7,721,357 | 0.00 | 45,845.84 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントトレンド中で利益率が0.22%と目標未達のため、現状はポジションを保持して様子見。 |
| 12/10 19:07 | ⚪ HOLD | 7,716,006 | 0.00 | 45,818.86 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレント中のため、利益確定条件（>=0.5%）未達のうちはポジションを維持して様子見する。 |
| 12/10 19:04 | ⚪ HOLD | 7,713,866 | 0.00 | 45,808.69 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満で、上位足がダウントレンドのため様子見継続。 |
| 12/10 19:01 | ⚪ HOLD | 7,706,022 | 0.00 | 45,762.50 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中であり、利益確定条件のモメンタム弱化（RSIやボリンジャー位置）を満たしていないためHOLD。 |
| 12/10 18:58 | ⚪ HOLD | 7,703,925 | 0.00 | 45,734.99 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドですが、5分足はSMA5>SMA20かつMACDヒストグラムが正であり、含み損も僅かなため様子見(HOLD)とします。 |
| 12/10 18:55 | ⚪ HOLD | 7,710,000 | 0.00 | 45,727.07 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中ですが、含み益が0.069%とまだ利益確定条件(>=0.5%)を満たしていないためHOLD |
| 12/10 18:52 | ⚪ HOLD | 7,710,000 | 0.00 | 45,772.44 | 0.60 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDで上値が重いが、含み益がわずかであり、明確な利益確定・損切り条件を満たさないため様子見。 |
| 12/10 18:49 | ⚪ HOLD | 7,726,777 | 0.00 | 45,878.58 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.28%であり確定基準(0.5%)未満。上位足はDOWNTRENDだが、5分足モメンタムは安定しているため様子見。 |
| 12/10 18:45 | ⚪ HOLD | 7,725,162 | 0.00 | 45,859.57 | 0.60 | [gemini-3.5-flash-lite] 含み益は出ているが、上位足はダウントレンド継続中のため、一旦様子見とする。 |
| 12/10 18:42 | ⚪ HOLD | 7,722,743 | 0.00 | 45,851.59 | 0.65 | [gemini-3.5-flash-lite] 含み益は+0.23%で利確条件(>=0.5%)未達。1時間足は下降トレンド中のため様子見を継続。 |
| 12/10 18:39 | ⚪ HOLD | 7,702,143 | 0.00 | 45,772.00 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中であり、含み損益が小さく利確・損切の条件を満たさないためポジションを保持。 |
| 12/10 18:37 | ⚪ HOLD | 7,682,313 | 0.00 | 45,633.72 | 0.60 | [gemini-3.5-flash-lite] 1h足はダウントレンド継続中。含み損は小さく、5分足のRSIも31と売られ過ぎ圏で推移しているため、トレンド崩壊による損切りをせず一時保有を継続。 |
| 12/10 18:34 | ⚪ HOLD | 7,684,496 | 0.00 | 45,634.99 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中だがRSIが低く売られ気味。含み損益が小さくトレンド崩壊条件に達していないため保持。 |
| 12/10 18:31 | ⚪ HOLD | 7,682,143 | 0.00 | 45,621.02 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中。含み損はあるがトレンドやMACDの崩壊シグナルは出ておらず、一旦様子見。 |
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
