# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 01:44:54 JST` / 状態更新: `2026-12-10 01:43:52 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,136.57 円** |
| **損益（初期 50,000 円比）** | 📉 **-863.43 円（-1.73%）** |
| **最新 BTC/JPY 価格** | 8,176,042 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00600830 BTC |
| **平均取得単価** | 8,184,540 円 |
| **損切り / 利確ライン** | 8,118,000 円 / 8,275,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 25 / 24 / 332（監視ログ 5763 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 01:43 | 🟢 BUY | 8,174,719 | 59.01 | 49,095.96 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンド、5分足はSMA5>SMA20で押し目買い条件を満たすためエントリー。 |
| 12/10 01:40 | ⚪ HOLD | 8,184,201 | 0.00 | 49,175.13 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足MACDヒストグラムがマイナスでボリュームも低いため様子見。 |
| 12/10 01:37 | ⚪ HOLD | 8,174,929 | 0.00 | 49,175.13 | 0.65 | [gemini-3.5-flash-lite] 1時間足はUPTRENDだが5分足のMACDヒストグラムがマイナスであり、出来高も弱いため様子見します。 |
| 12/10 01:34 | ⚪ HOLD | 8,191,835 | 0.00 | 49,175.13 | 0.80 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですが5分足ボリンジャーバンド上限付近(96.1%)かつMACDヒストグラムがマイナスで買いシグナルに適さないため |
| 12/10 01:31 | ⚪ HOLD | 8,179,352 | 0.00 | 49,175.13 | 0.75 | [gemini-3.5-flash] 1時間足は上昇トレンドだが1時間RSI(78.33)が買われ過ぎ。5分足MACD陰転かつ出来高比率が極端に低いため見送り。 |
| 12/10 01:28 | ⚪ HOLD | 8,165,518 | 0.00 | 49,175.13 | 0.65 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですが5分足MACDヒストグラムがマイナスでボリュームも控えめなため様子見。 |
| 12/10 01:25 | ⚪ HOLD | 8,182,594 | 0.00 | 49,175.13 | 0.70 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足のMACDヒストグラムがマイナスかつボリュームが低いため、様子見とする。 |
| 12/10 01:24 | ⚪ HOLD | 8,211,000 | 0.00 | 49,175.13 | 0.78 | [gemini-4-hydrogen] 1時間足は上昇傾向だが、5分足RSI(71.05)とBB位置(107.4%)が買われ過ぎ水準。MACDヒストグラム負値・出来高比率(0.62)も弱いため押し目待ちでHOLD。 |
| 12/10 01:23 | 🔴 SELL | 8,187,839 | 59.08 | 49,175.13 | 0.80 | [gemini-3.5-flash-lite] RSIが69.19と買われすぎ圏にあり、ボリンジャーバンド上限付近(94.2%)かつMACDヒストグラムがマイナスに転じているため利食い売りに適した局面です。 |
| 12/10 01:22 | ⚪ HOLD | 8,158,531 | 0.00 | 49,070.81 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足のMACDヒストグラムがマイナスで、含み損も許容範囲内のため様子見。 |
| 12/10 01:19 | ⚪ HOLD | 8,172,682 | 0.00 | 49,127.75 | 0.70 | [gemini-3.5-flash-lite] 含み損が軽微で1時間足は上昇トレンド中。MACDヒストグラムが負ですがSMA5>SMA20を維持しており様子見継続。 |
| 12/10 01:15 | ⚪ HOLD | 8,162,987 | 0.00 | 49,084.20 | 0.65 | [gemini-3.5-flash-lite] 含み損が目標利益率未満かつMACDヒストグラムが負のため、トレンド継続を見極めるためHOLD。 |
| 12/10 01:12 | ⚪ HOLD | 8,180,210 | 0.00 | 49,168.92 | 0.72 | [gemini-4-hydrogen] 1時間足は上昇トレンド継続、5分足もSMA5>SMA20で直近陽線回復中。含み損益-0.07%で利確・損切り条件に該当せずHOLD。 |
| 12/10 01:10 | ⚪ HOLD | 8,159,235 | 0.00 | 49,038.18 | 0.70 | [gemini-3.5-flash-lite] 1時間足はUPTRENDだが、含み損が浅く、5分足MACDヒストグラムがマイナスで勢いが弱いためHOLD。 |
| 12/10 01:07 | ⚪ HOLD | 8,155,000 | 0.00 | 49,041.73 | 0.70 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足MACDヒストグラムがマイナスでモメンタム低下中。損益率も条件未達のためHOLD。 |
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
