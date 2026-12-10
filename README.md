# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 16:15:04 JST` / 状態更新: `2026-12-10 16:13:46 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,668.52 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,331.48 円（-6.66%）** |
| **最新 BTC/JPY 価格** | 7,840,571 円 |
| **現金残高（JPY）** | 46,668.52 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 43 / 43 / 628（監視ログ 10605 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 16:13 | ⚪ HOLD | 7,850,000 | 0.00 | 46,668.52 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントRENDでボリュームも低く、明確な押し目やオーバーソルドの条件を満たさないためHOLD。 |
| 12/10 16:10 | ⚪ HOLD | 7,865,140 | 0.00 | 46,668.52 | 0.60 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ルールに従い現金保有時は慎重に様子見とするためHOLDします。 |
| 12/10 16:07 | ⚪ HOLD | 7,869,105 | 0.00 | 46,668.52 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントRENDであり、ボリンジャーバンドの上限近傍かつ出来高が低いため、新規買いは見送り様子見。 |
| 12/10 16:04 | 🔴 SELL | 7,866,662 | 56.07 | 46,668.52 | 0.75 | [gemini-3.5-flash-lite] ボリンジャーバンド上限付近に到達し、短期的な勢いが弱まっているため利益確定売り。 |
| 12/10 16:01 | ⚪ HOLD | 7,863,248 | 0.00 | 46,704.31 | 0.60 | [gemini-3.5-flash-lite] 含み益はわずかで、1時間足はダウントレンド中。ボリンジャー上限近くでモメンタム様子見のためHOLD。 |
| 12/10 15:58 | ⚪ HOLD | 7,854,652 | 0.00 | 46,675.34 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントトレンドだが5分足のSMA5>SMA20とMACDヒストグラムプラスを維持しており、損益率が条件に達していないためHOLD |
| 12/10 15:55 | ⚪ HOLD | 7,854,651 | 0.00 | 46,678.69 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中であり、含み損小幅かつ明確な利確・損切条件に達していないため保有継続。 |
| 12/10 15:52 | ⚪ HOLD | 7,852,436 | 0.00 | 46,658.71 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足のMACDヒストグラムがプラスで推移しており、損益率も軽微なマイナス圏のため様子見。 |
| 12/10 15:48 | ⚪ HOLD | 7,863,105 | 0.00 | 46,708.02 | 0.65 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDですが、5分足の利幅とモメンタムが未だ明確な崩れに至らず、利益も微小のため様子見。 |
| 12/10 15:45 | ⚪ HOLD | 7,849,904 | 0.00 | 46,625.05 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中だが、5分足のモメンタムは安定しており、損益率・条件ともに決済または追加のシグナル条件を満たさないためHOLD。 |
| 12/10 15:43 | ⚪ HOLD | 7,834,020 | 0.00 | 46,535.71 | 0.65 | [gemini-3.5-flash-lite] 1時間足下落トレンド継続中だが含み損が浅く、5分足MACDヒストグラムがプラス圏のため様子見。 |
| 12/10 15:40 | ⚪ HOLD | 7,834,041 | 0.00 | 46,497.85 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、含み損はあるがSMA5<SMA20かつMACDヒストグラムが極端な悪化ではないため様子見。 |
| 12/10 15:37 | ⚪ HOLD | 7,830,000 | 0.00 | 46,506.83 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンドですが、5分足はボリンジャー下限付近で様子見。未だ損切り水準に達せずホールド継続。 |
| 12/10 15:34 | ⚪ HOLD | 7,847,446 | 0.00 | 46,606.58 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが含み損は軽微で、MACDヒストグラムがプラス圏にあり5分足はもみ合いのため様子見。 |
| 12/10 15:30 | ⚪ HOLD | 7,836,616 | 0.00 | 46,548.62 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドで損益率は未達。5分足SMA5<SMA20かつモメンタム弱いため、今回はHOLD。 |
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
