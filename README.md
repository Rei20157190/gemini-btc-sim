# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 05:29:52 JST` / 状態更新: `2026-12-10 05:28:30 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,481.25 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,518.75 円（-3.04%）** |
| **最新 BTC/JPY 価格** | 8,001,232 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00605166 BTC |
| **平均取得単価** | 7,972,311 円 |
| **損切り / 利確ライン** | 7,875,000 円 / 8,110,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 33 / 32 / 418（監視ログ 6972 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 05:28 | ⚪ HOLD | 7,998,074 | 0.00 | 48,392.14 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足はSMA5<SMA20で調整中。含み益は0.5%未満で利確条件に達せず保有継続。 |
| 12/10 05:25 | ⚪ HOLD | 8,010,358 | 0.00 | 48,456.07 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.477%で条件の0.5%に未達かつ、上位足は上昇トレンドのためホールドを維持します。 |
| 12/10 05:23 | ⚪ HOLD | 7,987,084 | 0.00 | 48,316.38 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、5分足はSMA5<SMA20かつMACDヒストグラムが負でモメンタムが低下しているため、利益確定条件の未達を確認しつつHOLDとします。 |
| 12/10 05:21 | 🟢 BUY | 7,962,744 | 57.89 | 48,161.45 | 0.65 | [gemini-3.5-flash-lite] 1h上昇トレンド継続中。5分足RSI低下及びボリンジャー下限近辺での反発狙いの押し目買い。 |
| 12/10 05:20 | ⚪ HOLD | 7,982,851 | 0.00 | 48,245.73 | 0.60 | [gemini-3.5-flash-lite] 1h足トレンドは上向きだが5分足で下落圧力が強くMACDヒストグラムが負のため様子見。 |
| 12/10 05:18 | ⚪ HOLD | 8,004,336 | 0.00 | 48,245.73 | 0.60 | [gemini-3.5-flash-lite] 1時間足上昇トレンドだが5分足の出来高が非常に低くモメンタムが弱いため、今回は様子見（HOLD）とする。 |
| 12/10 05:15 | ⚪ HOLD | 8,026,156 | 0.00 | 48,245.73 | 0.60 | [gemini-3.5-flash-lite] 1hは上昇トレンドだが5分足のボリューム比率が非常に低く、売買シグタルの確実性が不足しているため様子見。 |
| 12/10 05:12 | ⚪ HOLD | 8,046,683 | 0.00 | 48,245.73 | 0.50 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですが5分足の出来高が低く、MACDヒストグラムも縮小気味のため様子見 |
| 12/10 05:12 | ⚪ HOLD | 8,069,614 | 0.00 | 48,245.73 | 0.60 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが5分足のボリュームが低く、マクロの金利引き上げヘッドラインも考慮し今回は様子見とします。 |
| 12/10 05:11 | ⚪ HOLD | 8,044,131 | 0.00 | 48,245.73 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが5分足の出来高比率が低く、明確なエントリーシグナルが出るまで様子見します。 |
| 12/10 05:10 | ⚪ HOLD | 8,068,623 | 0.00 | 48,245.73 | 0.80 | [再エントリー待機(138s/300s)] [gemini-3.5-flash] 1時間足が上昇トレンド中、5分足でMACDヒストグラムが陽転し出来高も増加。絶好の買いシグナル。 |
| 12/10 05:08 | ⚪ HOLD | 8,091,650 | 0.00 | 48,245.73 | 0.75 | [再エントリー待機(59s/300s)] [gemini-3.5-flash-lite] 1h上昇トレンド継続、5分足MACDヒストグラムがプラス転換し出来高も増加しているため買い。 |
| 12/10 05:07 | 🔴 SELL | 8,118,622 | 57.96 | 48,245.73 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.71%となり目標を達成。1時間足RSIが高水準で利益確定条件を満たしたため売却。 |
| 12/10 05:07 | ⚪ HOLD | 8,100,899 | 0.00 | 48,198.25 | 0.72 | [gemini-4-hydrogen] 1時間足は上昇トレンド、5分足もMACDヒストグラムがプラスで反発中。含み益+0.44%は利確基準未満のためHOLD。 |
| 12/10 05:06 | ⚪ HOLD | 8,079,606 | 0.00 | 48,087.48 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.175%で利益確定基準(>=0.5%)に未達。1時間足は上昇トレンドのためホールドを継続。 |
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
