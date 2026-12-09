# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 05:14:59 JST` / 状態更新: `2026-12-10 05:12:42 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,245.73 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,754.27 円（-3.51%）** |
| **最新 BTC/JPY 価格** | 8,034,154 円 |
| **現金残高（JPY）** | 48,245.73 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 32 / 32 / 412（監視ログ 6887 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 05:12 | ⚪ HOLD | 8,046,683 | 0.00 | 48,245.73 | 0.50 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですが5分足の出来高が低く、MACDヒストグラムも縮小気味のため様子見 |
| 12/10 05:12 | ⚪ HOLD | 8,069,614 | 0.00 | 48,245.73 | 0.60 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが5分足のボリュームが低く、マクロの金利引き上げヘッドラインも考慮し今回は様子見とします。 |
| 12/10 05:11 | ⚪ HOLD | 8,044,131 | 0.00 | 48,245.73 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが5分足の出来高比率が低く、明確なエントリーシグナルが出るまで様子見します。 |
| 12/10 05:10 | ⚪ HOLD | 8,068,623 | 0.00 | 48,245.73 | 0.80 | [再エントリー待機(138s/300s)] [gemini-3.5-flash] 1時間足が上昇トレンド中、5分足でMACDヒストグラムが陽転し出来高も増加。絶好の買いシグナル。 |
| 12/10 05:08 | ⚪ HOLD | 8,091,650 | 0.00 | 48,245.73 | 0.75 | [再エントリー待機(59s/300s)] [gemini-3.5-flash-lite] 1h上昇トレンド継続、5分足MACDヒストグラムがプラス転換し出来高も増加しているため買い。 |
| 12/10 05:07 | 🔴 SELL | 8,118,622 | 57.96 | 48,245.73 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.71%となり目標を達成。1時間足RSIが高水準で利益確定条件を満たしたため売却。 |
| 12/10 05:07 | ⚪ HOLD | 8,100,899 | 0.00 | 48,198.25 | 0.72 | [gemini-4-hydrogen] 1時間足は上昇トレンド、5分足もMACDヒストグラムがプラスで反発中。含み益+0.44%は利確基準未満のためHOLD。 |
| 12/10 05:06 | ⚪ HOLD | 8,079,606 | 0.00 | 48,087.48 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.175%で利益確定基準(>=0.5%)に未達。1時間足は上昇トレンドのためホールドを継続。 |
| 12/10 05:06 | 🟢 BUY | 8,055,807 | 57.59 | 47,912.45 | 0.75 | [gemini-3.5-flash-lite] 上位足上昇トレンド中、5分足MACDヒストグラムがプラス反転しRSI42と押し目買いの好機。 |
| 12/10 05:02 | ⚪ HOLD | 8,052,813 | 0.00 | 47,987.54 | 0.65 | [gemini-4-hydrogen] 1時間足は上昇傾向だが、5分足はSMA5<SMA20・MACD負・出来高比0.74と弱く好転確認待ち。 |
| 12/10 05:01 | ⚪ HOLD | 8,032,271 | 0.00 | 47,987.54 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足のボリュームが低くSMA5<SMA20のため、様子見してHOLD。 |
| 12/10 04:57 | ⚪ HOLD | 8,035,086 | 0.00 | 47,987.54 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足はSMA5<SMA20かつ出来高が低調で様子見が必要。 |
| 12/10 04:55 | 🔴 SELL | 8,056,259 | 57.65 | 47,987.54 | 0.80 | [gemini-3.5-flash-lite] 含み益が0.60%に達し、5分足の短期モメンタム低下およびMACDヒストグラムのマイナス継続のため利益確定 |
| 12/10 04:55 | ⚪ HOLD | 8,028,303 | 0.00 | 47,962.42 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足のモメンタムが弱く、利益率が0.5%未満のため現状維持。 |
| 12/10 04:52 | ⚪ HOLD | 8,013,503 | 0.00 | 47,799.98 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが5分足はSMA5<SMA20かつMACD負圏内で、損益率やモメンタムが条件を満たさないため様子見します。 |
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
