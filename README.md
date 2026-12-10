# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 12:59:44 JST` / 状態更新: `2026-12-10 12:57:05 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,800.25 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,199.75 円（-6.40%）** |
| **最新 BTC/JPY 価格** | 7,888,950 円 |
| **現金残高（JPY）** | 46,800.25 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 41 / 41 / 566（監視ログ 9502 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 12:57 | ⚪ HOLD | 7,884,912 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 上位足はダウントトレンドで悪材料ニュースもあり、RSI39だがボリュームが低くリバーサル確認できないためHOLD。 |
| 12/10 12:53 | ⚪ HOLD | 7,889,303 | 0.00 | 46,800.25 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンドかつ悪材料ニュースあり。RSIやボリバンは売られすぎ圏未到達のため様子見。 |
| 12/10 12:50 | ⚪ HOLD | 7,891,351 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足はダウントレンドかつ悪材料ニュースあり。キャッシュ保持で様子見。 |
| 12/10 12:47 | ⚪ HOLD | 7,885,000 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1h足はダウントレントであり、悪材料ニュースや低調な出来高を考慮し、買い見送りで様子見。 |
| 12/10 12:45 | ⚪ HOLD | 7,905,301 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 上位足はダウントトレンド中であり、マクロリスク要因や出来高低下を考慮して様子見（HOLD）とします。 |
| 12/10 12:42 | ⚪ HOLD | 7,905,458 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、マクロの逆風や低ボリュームを考慮して今回は様子見。 |
| 12/10 12:39 | ⚪ HOLD | 7,905,458 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足はダウントレンジであり、悪材料ニュースや低調な出来高を考慮して今回は様子見します。 |
| 12/10 12:35 | ⚪ HOLD | 7,907,426 | 0.00 | 46,800.25 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントRENDであり、ボリュームも低調なため様子見。 |
| 12/10 12:34 | ⚪ HOLD | 7,928,181 | 0.00 | 46,800.25 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントトレンド中で悪材料ヘッドラインもあり、買基準(RSI・ボリンジャー過熱)を満たさないため見送り。 |
| 12/10 12:30 | ⚪ HOLD | 7,923,887 | 0.00 | 46,800.25 | 0.80 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で、ボリンジャーバンド上限付近かつニュースに悪材料が含まれるため慎重に様子見。 |
| 12/10 12:29 | ⚪ HOLD | 7,920,610 | 0.00 | 46,800.25 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントトレンドであり、ボリンジャーバンド位置が87%と高いため、新規買いは見送り様子見。 |
| 12/10 12:25 | ⚪ HOLD | 7,923,886 | 0.00 | 46,800.25 | 0.75 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、ボリンジャーバンド上限付近かつposition_pct>85%のため新規買いは見送り |
| 12/10 12:25 | ⚪ HOLD | 7,944,036 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ボリンジャーバンド上限を超過(112.2%)しているため買いを見送り。 |
| 12/10 12:25 | ⚪ HOLD | 7,915,008 | 0.00 | 46,800.25 | 0.60 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、悪材料ニュースもあるため、慎重を期して今回はホールド。 |
| 12/10 12:22 | ⚪ HOLD | 7,904,122 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で悪材料ニュースもあり、5分足も出来高不足のため様子見 |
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
