# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 12:15:08 JST` / 状態更新: `2026-12-10 12:14:01 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,800.25 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,199.75 円（-6.40%）** |
| **最新 BTC/JPY 価格** | 7,890,386 円 |
| **現金残高（JPY）** | 46,800.25 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 41 / 41 / 549（監視ログ 9247 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 12:14 | ⚪ HOLD | 7,880,000 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足はダウントレンドで悪材料ニュースもあり、5分足も売優勢のため様子見 |
| 12/10 12:10 | ⚪ HOLD | 7,888,387 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、5分足のボリュームも低調なため、慎重を期してポジションを持たず見送ります。 |
| 12/10 12:10 | ⚪ HOLD | 7,909,474 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 上位足はダウントRENDでリスク市場にネガティブなニュースがあり、出来高も低いため様子見。 |
| 12/10 12:06 | ⚪ HOLD | 7,913,997 | 0.00 | 46,800.25 | 0.85 | [gemini-3.5-flash] 1時間足が下降トレンド中で、5分足の過売れサイン（RSI<35、BB<15%）も未点灯のため見送り。 |
| 12/10 12:04 | ⚪ HOLD | 7,892,500 | 0.00 | 46,800.25 | 0.75 | [gemini-3.5-flash-lite] 1時間足がダウントレンドで、悪材料ニュースや低出来高（volume_ratio=0.15）を考慮し、キャッシュを保持して様子見。 |
| 12/10 12:01 | ⚪ HOLD | 7,898,301 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足は下降トレンド中で、悪材料ニュースや低い出来高を考慮し、キャッシュポジションを維持します。 |
| 12/10 11:58 | ⚪ HOLD | 7,895,649 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足は横ばいだが、出来高が非常に低く、マクロの悪材料ニュースもあるためBUYを見送りHOLDします。 |
| 12/10 11:55 | ⚪ HOLD | 7,882,291 | 0.00 | 46,800.25 | 0.65 | [gemini-3.5-flash-lite] 1時間足は横ばいだが直近ニュースにリスクオフ要因があり、5分足の出来高も低調なため様子見。 |
| 12/10 11:52 | ⚪ HOLD | 7,885,726 | 0.00 | 46,800.25 | 0.65 | [gemini-3.5-flash-lite] 1hはSIDEWAYSだが、悪材料ニュースや低出来高（volume_ratio 0.26）のため様子見。 |
| 12/10 11:48 | ⚪ HOLD | 7,895,007 | 0.00 | 46,800.25 | 0.60 | [gemini-3.5-flash-lite] 1時間足SIDEWAYSだが、出来高薄くニュース悪材料あり。様子見。 |
| 12/10 11:45 | ⚪ HOLD | 7,889,671 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash-lite] 1時間足は横ばいだが、マイナスニュースや低調な出来高を考慮し、新規買いは見送りHOLD。 |
| 12/10 11:42 | ⚪ HOLD | 7,895,012 | 0.00 | 46,800.25 | 0.65 | [gemini-3.5-flash-lite] 1時間足は横ばいだが、データセンター建設停止やFRB利上げ等の悪材料ニュースがあり、出来高も低いためBUYは見送り観望する。 |
| 12/10 11:39 | ⚪ HOLD | 7,897,512 | 0.00 | 46,800.25 | 0.70 | [gemini-3.5-flash] 1時間足はレンジ傾向。5分足SMA5がSMA20を下回っており、出来高比率も0.63と低調なため、様子見が妥当と判断。 |
| 12/10 11:36 | ⚪ HOLD | 7,918,739 | 0.00 | 46,800.25 | 0.60 | [gemini-3.5-flash-lite] 1hはSIDEWAYSだが、データセンター建設一時停止の悪材料や出来高不足、SMA5<SMA20のため様子見 |
| 12/10 11:33 | ⚪ HOLD | 7,919,786 | 0.00 | 46,800.25 | 0.60 | [gemini-3.5-flash-lite] 1時間足はサイドウェイズで悪材料ニュースもあり、5分足はSMA5<SMA20で慎重姿勢をとるため見送り。 |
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
