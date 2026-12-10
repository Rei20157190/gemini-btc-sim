# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 10:44:56 JST` / 状態更新: `2026-12-10 10:44:38 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **47,032.74 円** |
| **損益（初期 50,000 円比）** | 📉 **-2,967.26 円（-5.93%）** |
| **最新 BTC/JPY 価格** | 7,925,008 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593548 BTC |
| **平均取得単価** | 7,942,829 円 |
| **損切り / 利確ライン** | 7,890,000 円 / 8,010,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 40 / 39 / 517（監視ログ 8744 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 10:44 | ⚪ HOLD | 7,930,001 | 0.00 | 47,064.02 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準ですが、5分足のトレンドは下向きのため、利益確定や損切り条件を満たすまでホールドします。 |
| 12/10 10:41 | 🟢 BUY | 7,933,297 | 56.57 | 47,076.03 | 0.75 | [gemini-3.5-flash-lite] 1hは上昇トレンド継続中、5分足はRSI14が23.5と強く売られボリンジャー下限付近に位置するため逆張りで打診買い |
| 12/10 10:38 | ⚪ HOLD | 7,948,187 | 0.00 | 47,144.48 | 0.72 | [再エントリー待機(188s/300s)] [gemini-3.5-flash-lite] 1時間足はUPTRENDで、5分足はRSI<25、ボリンジャー下限付近の過売状態から反発を狙う押し目買い。 |
| 12/10 10:35 | 🔴 SELL | 7,953,869 | 56.64 | 47,144.48 | 0.85 | [gemini-3.5-flash] 5分足SMA5がSMA20を下回りMACDヒストグラムも陰転中でトレンド崩壊のため損切り実行。 |
| 12/10 10:34 | ⚪ HOLD | 7,979,498 | 0.00 | 47,306.61 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上向きだが5分足でSMA5<SMA20かつモメンタム弱いため、含み損だが様子見を継続。 |
| 12/10 10:30 | ⚪ HOLD | 7,968,295 | 0.00 | 47,286.73 | 0.60 | [gemini-3.5-flash-lite] 含み損が0.5%を超えていますが、RSI(14)=27.7で売られ過ぎ圏かつ上位足は上昇トレンドのため様子見。 |
| 12/10 10:28 | ⚪ HOLD | 7,985,833 | 0.00 | 47,390.84 | 0.60 | [gemini-3.5-flash-lite] 保有中で含み損益が条件(-0.41%)に達しておらず、トレンド転換シグナルもないためHOLD。 |
| 12/10 10:25 | ⚪ HOLD | 8,004,110 | 0.00 | 47,425.08 | 0.60 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが5分足でSMA5<SMA20かつMACD負のため、利益確定や損切り条件を満たすまで様子見。 |
| 12/10 10:22 | ⚪ HOLD | 7,995,453 | 0.00 | 47,426.67 | 0.60 | [gemini-3.5-flash-lite] 1時間足はUPTRENDだが5分足のSMA5<SMA20かつMACD負のため、一旦様子見を継続。 |
| 12/10 10:18 | ⚪ HOLD | 7,980,076 | 0.00 | 47,356.64 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足は売られ過ぎ領域で推移。含み損があるが明確な反転シグナルや損切り水準割れがないためHOLD。 |
| 12/10 10:15 | ⚪ HOLD | 7,986,765 | 0.00 | 47,396.34 | 0.70 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準ですが、5分足は下落トレンド継続中で利益確定・損切りの条件を満たさないためHOLD。 |
| 12/10 10:13 | ⚪ HOLD | 8,000,800 | 0.00 | 47,476.66 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域(30.09)だが、まだ明確な反転シグナルがなく含み損中のためホールド。 |
| 12/10 10:10 | ⚪ HOLD | 8,010,000 | 0.00 | 47,544.40 | 0.60 | [gemini-3.5-flash-lite] BTCは保有中で含み損益が小さく利確・損切条件に未達。5分足は弱いが1時間足上昇トレンド中のためホールド。 |
| 12/10 10:07 | 🟢 BUY | 8,009,137 | 57.10 | 47,519.59 | 0.72 | [gemini-3.5-flash-lite] 1時間足上昇トレンド中、5分足はRSI27.86・ボリンジャー下限付近(9.1%)の売られ過ぎ反転狙いで買い。 |
| 12/10 10:04 | ⚪ HOLD | 8,007,000 | 0.00 | 47,586.17 | 0.75 | [再エントリー待機(122s/300s)] [gemini-3.5-flash-lite] 上位足上昇トレンド中、5分足RSI14が26.9と売られすぎ水準かつBB下限付近に到達したため打診買い。 |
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
