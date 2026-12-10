# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 14:59:54 JST` / 状態更新: `2026-12-10 14:58:35 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,578.95 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,421.05 円（-6.84%）** |
| **最新 BTC/JPY 価格** | 7,838,544 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593957 BTC |
| **平均取得単価** | 7,861,004 円 |
| **損切り / 利確ライン** | 7,800,000 円 / 7,890,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 43 / 42 / 604（監視ログ 10181 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 14:58 | ⚪ HOLD | 7,838,422 | 0.00 | 46,553.18 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中で、5分足もSMA5<SMA20かつMACDヒストグラムがマイナス。含み損は僅少のため一旦様子見。 |
| 12/10 14:55 | ⚪ HOLD | 7,850,000 | 0.00 | 46,622.89 | 0.60 | [gemini-3.5-flash-lite] 1時間足はDOWNTRENDであり、含み損小で明確なトレンド崩壊や利確条件を満たさないため様子見。 |
| 12/10 14:52 | ⚪ HOLD | 7,843,289 | 0.00 | 46,568.40 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントトレンド中だが損益率が目標に達しておらず、トレンドブレイク条件も満たさないためHOLD。 |
| 12/10 14:49 | ⚪ HOLD | 7,828,759 | 0.00 | 46,556.28 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンド、5分足は下位バンド付近で推移。含み損はあるが明確なトレンド崩壊シグナルではないため様子見。 |
| 12/10 14:45 | ⚪ HOLD | 7,826,933 | 0.00 | 46,530.82 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足はRSI(28.48)とボリンジャーバンド下限付近で売られ過ぎ。現在の含み損(-0.43%)の損切条件を満たしていないためHOLD。 |
| 12/10 14:43 | ⚪ HOLD | 7,830,000 | 0.00 | 46,494.06 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で下落圧力が続いていますが、5分足RSIは売られ過ぎ水準にあるため様子見。 |
| 12/10 14:40 | ⚪ HOLD | 7,831,585 | 0.00 | 46,516.25 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中だがRSIやボリンジャー下限付近で売られ過ぎ。損切ライン未達のため現状は保有継続。 |
| 12/10 14:37 | ⚪ HOLD | 7,832,355 | 0.00 | 46,543.52 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足RSIが29.95と売られ過ぎ圏にあり下落一服の可能性があるため継続保有。 |
| 12/10 14:34 | ⚪ HOLD | 7,835,965 | 0.00 | 46,542.26 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンドでマクロ環境が弱いが、5分足はRSIが売られ過ぎ領域にあり現時点で損切条件には未達のため様子見。 |
| 12/10 14:30 | ⚪ HOLD | 7,834,845 | 0.00 | 46,535.60 | 0.65 | [gemini-3.5-flash-lite] 1h足下降トレンド中で含み損だが、5分足RSI低下やボリンジャー下抜け圏で安値圏にあるため、急な売却を避け一旦様子見。 |
| 12/10 14:26 | 🟢 BUY | 7,851,571 | 56.03 | 46,625.62 | 0.72 | [gemini-3.5-flash-lite] 1hは下落トレンドだが5分足RSIが34.48と売られ過ぎでボリンジャーバンド下限付近にあり逆張り反転の好機と判断。 |
| 12/10 14:25 | ⚪ HOLD | 7,870,722 | 0.00 | 46,690.96 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、マクロの弱気ニュースが重なっているため、新規買いは見送り様子見。 |
| 12/10 14:22 | ⚪ HOLD | 7,860,660 | 0.00 | 46,690.96 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、マクロの悪材料や低ボリュームも考慮し、慎重に様子見します。 |
| 12/10 14:18 | ⚪ HOLD | 7,872,176 | 0.00 | 46,690.96 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンドかつボリュームが低いため、現金保有を維持して様子見。 |
| 12/10 14:15 | ⚪ HOLD | 7,862,936 | 0.00 | 46,690.96 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントRENDで下落基調、直近ニュースも重く、積極的な買いの条件を満たさないためHOLD。 |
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
