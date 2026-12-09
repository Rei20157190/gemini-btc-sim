# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 21:14:05 JST` / 状態更新: `2026-12-09 21:11:35 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,813.95 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,186.05 円（-2.37%）** |
| **最新 BTC/JPY 価格** | 7,849,997 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00621834 BTC |
| **平均取得単価** | 7,860,292 円 |
| **損切り / 利確ライン** | 7,780,000 円 / 7,930,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 19 / 18 / 257（監視ログ 4623 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 21:11 | ⚪ HOLD | 7,843,065 | 0.00 | 48,774.87 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20が収斂中でモメンタムが明確に崩れていないため様子見します。 |
| 12/09 21:06 | ⚪ HOLD | 7,832,809 | 0.00 | 48,697.10 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますがトレンドの明確な崩壊はなく、様子見とします。 |
| 12/09 21:01 | ⚪ HOLD | 7,832,492 | 0.00 | 48,710.73 | 0.55 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20が接近しRSIも中立的であるため様子見とします。 |
| 12/09 20:56 | ⚪ HOLD | 7,830,644 | 0.00 | 48,708.44 | 0.60 | [gemini-3.5-flash-lite] 含み損中でトレンドがSMA5<SMA20かつ下降気味なため、ポジションを維持して様子見する。 |
| 12/09 20:51 | ⚪ HOLD | 7,848,609 | 0.00 | 48,794.41 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますがSMA5がSMA20を上回っており、トレンド崩壊とは言えないため様子見します。 |
| 12/09 20:45 | ⚪ HOLD | 7,835,924 | 0.00 | 48,713.68 | 0.60 | [gemini-3.5-flash-lite] 含み損が僅かでトレンドも明確な崩れはなく、ストップロスとテイクプロフィットの間にいるためHOLD。 |
| 12/09 20:41 | ⚪ HOLD | 7,848,752 | 0.00 | 48,800.44 | 0.60 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5がSMA20を上回っているため様子見。モメンタムの回復を待ちます。 |
| 12/09 20:36 | ⚪ HOLD | 7,870,000 | 0.00 | 48,931.01 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、RSIも64.39でモメンタム継続中のためポジションを維持します。 |
| 12/09 20:31 | ⚪ HOLD | 7,861,132 | 0.00 | 48,860.87 | 0.60 | [gemini-3.5-flash-lite] 含み益は出ているが未だ利食い目標に達しておらず、SMA5>SMA20で上昇モメンタムが継続中のためHOLD。 |
| 12/09 20:26 | ⚪ HOLD | 7,829,184 | 0.00 | 48,684.52 | 0.60 | [gemini-3.5-flash-lite] 含み損が約-0.4%であり、損益やトレンドが明確な決済・買増しの条件を満たさないため様子見。 |
| 12/09 20:21 | ⚪ HOLD | 7,821,037 | 0.00 | 48,636.82 | 0.65 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20が収斂しておりトレンドの方向感が出るのを待ちます。 |
| 12/09 20:15 | ⚪ HOLD | 7,832,155 | 0.00 | 48,709.26 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20のトレンドが明確に崩れておらず様子見を継続します。 |
| 12/09 20:11 | ⚪ HOLD | 7,831,156 | 0.00 | 48,691.70 | 0.65 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20のトレンドに明確な破綻はなくホールドして様子を見ます。 |
| 12/09 20:06 | ⚪ HOLD | 7,837,191 | 0.00 | 48,734.31 | 0.65 | [gemini-3.5-flash-lite] 含み損が0.5%未満で、SMA5>SMA20のトレンドは維持されているためホールドします。 |
| 12/09 20:01 | ⚪ HOLD | 7,846,559 | 0.00 | 48,792.57 | 0.65 | [gemini-3.5-flash-lite] 含み損が微小で、SMA5>SMA20のトレンドは維持されているため、自動損切・利確ラインに達するまで様子見。 |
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
