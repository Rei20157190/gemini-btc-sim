# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 17:29:50 JST` / 状態更新: `2026-12-10 17:29:49 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,178.15 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,821.85 円（-7.64%）** |
| **最新 BTC/JPY 価格** | 7,777,996 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593555 BTC |
| **平均取得単価** | 7,790,833 円 |
| **損切り / 利確ライン** | 7,745,000 円 / 7,830,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 46 / 45 / 650（監視ログ 11013 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 17:29 | 🟢 BUY | 7,781,484 | 55.49 | 46,178.15 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンドですが、5分足RSIが33.45と売られ過ぎ水準に達し、ボリンジャー下限付近で反発の兆しがあるため打診買い。 |
| 12/10 17:26 | ⚪ HOLD | 7,791,240 | 0.00 | 46,242.91 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、5分足もSMA5<SMA20で慎重姿勢が求められるため見送り。 |
| 12/10 17:23 | 🔴 SELL | 7,778,419 | 55.56 | 46,242.91 | 0.75 | [gemini-3.5-flash] 5分足でSMA5<SMA20かつMACDヒストグラム陰転とトレンド崩壊。上位足も下降傾向のため売却。 |
| 12/10 17:20 | ⚪ HOLD | 7,776,221 | 0.00 | 46,266.72 | 0.60 | [gemini-3.5-flash-lite] 1h足はダウントレンドだが、5分足はRSI31.98とボリンジャー下限付近で売られ過ぎ。既存の含み損ポジションを継続保有する。 |
| 12/10 17:17 | 🟢 BUY | 7,774,853 | 55.60 | 46,267.51 | 0.72 | [gemini-3.5-flash-lite] 1hは下落トレンドだが5分足でRSI14が31.5、BB位置4.5%と売られ過ぎ圏にあり、下髭陽線で反発の兆しが見えるため打診買い。 |
| 12/10 17:15 | ⚪ HOLD | 7,750,000 | 0.00 | 46,332.86 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、5分足ボリンジャーバンド下限を下回る売られすぎ状態。底固めを慎重に見極めるためHOLD。 |
| 12/10 17:13 | ⚪ HOLD | 7,771,847 | 0.00 | 46,332.86 | 0.72 | [再エントリー待機(132s/300s)] [gemini-3.5-flash-lite] 1時間足は下降トレンドですが、5分足でRSI14が25.8、ボリンジャーバンドが-10.3%と強く売られ過ぎの逆張り好機のため打診買い。 |
| 12/10 17:11 | 🔴 SELL | 7,782,278 | 55.67 | 46,332.86 | 1.00 | [自動損切り] 売気配(7783835円) <= 損切りライン(7787000円) |
| 12/10 17:10 | ⚪ HOLD | 7,801,134 | 0.00 | 46,500.92 | 0.70 | [gemini-3.5-flash-lite] 1h足はダウントレント継続中だが、現在含み損で5分足のRSIやBB下限付近で底固め中。様子見。 |
| 12/10 17:07 | ⚪ HOLD | 7,807,575 | 0.00 | 46,533.49 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントトレンド中ですが、含み損は許容範囲内であり、売却条件を満たす強い弱気モメンタム未達のためホールドします。 |
| 12/10 17:04 | ⚪ HOLD | 7,814,548 | 0.00 | 46,549.16 | 0.70 | [gemini-3.5-flash-lite] 1時間足はダウントレンドで、5分足もSMA5<SMA20、MACDヒストグラムがマイナス。含み損は軽微なため、様子見を継続。 |
| 12/10 17:01 | ⚪ HOLD | 7,808,677 | 0.00 | 46,544.73 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中だが、5分足ボリンジャーバンド下限付近で推移しており、明確な損切り条件未達のためホールド。 |
| 12/10 16:59 | ⚪ HOLD | 7,817,526 | 0.00 | 46,582.69 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中で含み損小幅。SMA5<SMA20かつMACD負だが、売られ過ぎ水準ではなく明確な崩壊もないためHOLD |
| 12/10 16:56 | ⚪ HOLD | 7,803,782 | 0.00 | 46,545.70 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足RSIが売られ過ぎ圏に近く、現状はトレンド崩壊による損切条件に達していないため保持。 |
| 12/10 16:52 | ⚪ HOLD | 7,819,465 | 0.00 | 46,598.52 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中ですが未だ損益率の条件(-0.125%)を満たさず、明確なトレンド崩壊シグナルもないためHOLD。 |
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
