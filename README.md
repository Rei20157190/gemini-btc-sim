# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 10:59:57 JST` / 状態更新: `2026-12-10 10:59:53 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,606.87 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,393.13 円（-6.79%）** |
| **最新 BTC/JPY 価格** | 7,877,820 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00591510 BTC |
| **平均取得単価** | 7,866,019 円 |
| **損切り / 利確ライン** | 7,804,000 円 / 7,950,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 41 / 40 / 523（監視ログ 8829 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 10:59 | ⚪ HOLD | 7,877,820 | 0.00 | 46,606.87 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが5分足はSMA5<SMA20かつMACD負圏内で、利益率未達のためホールドします。 |
| 12/10 10:56 | ⚪ HOLD | 7,885,008 | 0.00 | 46,609.36 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.5%未満かつモメンタム未回復のため、保有を継続して様子見します。 |
| 12/10 10:54 | 🟢 BUY | 7,856,580 | 55.83 | 46,463.16 | 0.75 | [gemini-3.5-flash-lite] 1時間足はUPTRENDで5分足RSIが17.5と歴史的売られ過ぎ。ボリンジャー下限割れから逆張りで打診買い。 |
| 12/10 10:52 | ⚪ HOLD | 7,877,975 | 0.00 | 46,528.30 | 0.75 | [再エントリー待機(193s/300s)] [gemini-3.5-flash-lite] 1時間足は上昇トレンド中で、5分足はRSIが21と強く売られボリンジャー下限に達したため打診買いを狙う。 |
| 12/10 10:50 | ⚪ HOLD | 7,858,139 | 0.00 | 46,528.30 | 0.80 | [再エントリー待機(103s/300s)] [gemini-3.5-flash-lite] 1時間足はUPTREND、5分足はボリンジャー下限割れかつRSI14が18.55と歴史的な売られ過ぎ水準にあるため逆張り買い。損益比率を考慮。 |
| 12/10 10:48 | 🔴 SELL | 7,848,430 | 55.90 | 46,528.30 | 1.00 | [自動損切り] 売気配(7850000円) <= 損切りライン(7850000円) |
| 12/10 10:47 | ⚪ HOLD | 7,875,008 | 0.00 | 46,729.90 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎだが、短期トレンドが下向きで含み損中。1時間足は上向きのためパニック売りを避け様子見。 |
| 12/10 10:45 | ⚪ HOLD | 7,900,000 | 0.00 | 46,890.29 | 0.65 | [gemini-3.5-flash-lite] RSIは19.5と超売られ過ぎですが、短期下落トレンド継続中で含み損中のためホールドして反転を待ちます。 |
| 12/10 10:44 | ⚪ HOLD | 7,930,001 | 0.00 | 47,064.02 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準ですが、5分足のトレンドは下向きのため、利益確定や損切り条件を満たすまでホールドします。 |
| 12/10 10:41 | 🟢 BUY | 7,933,297 | 56.57 | 47,076.03 | 0.75 | [gemini-3.5-flash-lite] 1hは上昇トレンド継続中、5分足はRSI14が23.5と強く売られボリンジャー下限付近に位置するため逆張りで打診買い |
| 12/10 10:38 | ⚪ HOLD | 7,948,187 | 0.00 | 47,144.48 | 0.72 | [再エントリー待機(188s/300s)] [gemini-3.5-flash-lite] 1時間足はUPTRENDで、5分足はRSI<25、ボリンジャー下限付近の過売状態から反発を狙う押し目買い。 |
| 12/10 10:35 | 🔴 SELL | 7,953,869 | 56.64 | 47,144.48 | 0.85 | [gemini-3.5-flash] 5分足SMA5がSMA20を下回りMACDヒストグラムも陰転中でトレンド崩壊のため損切り実行。 |
| 12/10 10:34 | ⚪ HOLD | 7,979,498 | 0.00 | 47,306.61 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上向きだが5分足でSMA5<SMA20かつモメンタム弱いため、含み損だが様子見を継続。 |
| 12/10 10:30 | ⚪ HOLD | 7,968,295 | 0.00 | 47,286.73 | 0.60 | [gemini-3.5-flash-lite] 含み損が0.5%を超えていますが、RSI(14)=27.7で売られ過ぎ圏かつ上位足は上昇トレンドのため様子見。 |
| 12/10 10:28 | ⚪ HOLD | 7,985,833 | 0.00 | 47,390.84 | 0.60 | [gemini-3.5-flash-lite] 保有中で含み損益が条件(-0.41%)に達しておらず、トレンド転換シグナルもないためHOLD。 |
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
