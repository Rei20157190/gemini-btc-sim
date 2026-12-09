# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 13:58:44 JST` / 状態更新: `2026-12-09 13:56:15 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,442.18 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,557.82 円（-3.12%）** |
| **最新 BTC/JPY 価格** | 7,650,319 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00632941 BTC |
| **平均取得単価** | 7,635,054 円 |
| **損切り / 利確ライン** | 7,546,000 円 / 7,700,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 14 / 13 / 170（監視ログ 3109 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 13:56 | ⚪ HOLD | 7,661,048 | 0.00 | 48,487.29 | 0.70 | [gemini-3.5-flash-lite] 含み益は0.34%で利食い基準(0.5%)未満であり、SMA5>SMA20の上昇トレンドが継続中なためホールドします。 |
| 12/09 13:51 | ⚪ HOLD | 7,661,191 | 0.00 | 48,480.03 | 0.70 | [gemini-3.5-flash-lite] 保有中で含み益が0.5%未満、RSIが64.72と過熱感はあるが上昇トレンドが継続中のため様子見。 |
| 12/09 13:45 | ⚪ HOLD | 7,650,042 | 0.00 | 48,420.12 | 0.70 | [gemini-3.5-flash-lite] 含み益は0.19%で利確条件（0.5%以上）に達しておらず、SMA5>SMA20かつ上昇トレンド継続中のため保有維持。 |
| 12/09 13:42 | ⚪ HOLD | 7,639,989 | 0.00 | 48,356.62 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満で勢いも弱いためホールドします。 |
| 12/09 13:36 | ⚪ HOLD | 7,639,713 | 0.00 | 48,354.87 | 0.60 | [gemini-3.5-flash-lite] 含み益が小さく上昇モメンタムも限定的なため、ポジションを維持して様子を見ます。 |
| 12/09 13:31 | ⚪ HOLD | 7,648,931 | 0.00 | 48,348.42 | 0.65 | [gemini-3.5-flash-lite] SMA5はSMA20を上回っており上昇トレンド継続中ですが、含み益が目標の0.5%未満のためホールドします。 |
| 12/09 13:26 | ⚪ HOLD | 7,630,999 | 0.00 | 48,299.73 | 0.65 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5とSMA20の上昇トレンドが継続中のため現状維持とします。 |
| 12/09 13:21 | ⚪ HOLD | 7,629,729 | 0.00 | 48,284.09 | 0.60 | [gemini-3.5-flash-lite] 含み損益率が微マイナスでモメンタムが低下中。現在のところ明確な利食いや損切りの条件に達していないためホールドします。 |
| 12/09 13:15 | ⚪ HOLD | 7,633,386 | 0.00 | 48,314.82 | 0.60 | [gemini-3.5-flash-lite] 含み損益が小さく、SMA5とSMA20の上昇トレンドが継続しているため様子見。 |
| 12/09 13:13 | ⚪ HOLD | 7,649,594 | 0.00 | 48,429.21 | 0.70 | [gemini-3.5-flash-lite] 含み益は出ているが目標の0.5%に達しておらず、上昇トレンドが継続中のためポジションを保持します。 |
| 12/09 13:07 | ⚪ HOLD | 7,655,000 | 0.00 | 48,379.72 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、上昇トレンドが継続しているため保有を継続します。 |
| 12/09 13:06 | ⚪ HOLD | 7,628,906 | 0.00 | 48,315.82 | 0.65 | [gemini-3.5-flash-lite] 含み損が小さく、SMA5>SMA20で上昇トレンド維持中。利食い条件には達していないためホールド継続。 |
| 12/09 13:00 | ⚪ HOLD | 7,637,434 | 0.00 | 48,321.83 | 0.70 | [gemini-3.5-flash-lite] BTCを保有中。SMA5>SMA20で上昇トレンド継続中だが利益率が目標の0.5%未満のためホールド。 |
| 12/09 12:55 | 🟢 BUY | 7,625,892 | 57.99 | 48,244.04 | 0.80 | [gemini-3.5-flash-lite] SMA5 > SMA20で上昇モメンタムが強く、RSIも適正水準のため買いエントリー。 |
| 12/09 12:55 | 🔴 SELL | 7,614,503 | 58.06 | 48,325.40 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.83%に達し、SMA5 > SMA20の強力な上昇トレンド継続中のため利食い売りを実行。 |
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
