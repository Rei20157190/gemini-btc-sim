# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-08 23:19:23 JST` / 状態更新: `2026-12-08 23:19:18 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,871.00 円** |
| **損益（初期 50,000 円比）** | 📉 **-129.00 円（-0.26%）** |
| **最新 BTC/JPY 価格** | 7,645,429 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00652202 BTC |
| **平均取得単価** | 7,645,677 円 |
| **損切り / 利確ライン** | 7,580,000 円 / 7,717,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 2 / 1 / 12（監視ログ 194 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/08 23:19 | ⚪ HOLD | 7,645,429 | 0.00 | 49,870.23 | 0.60 | [gemini-3.5-flash-lite] 含み損益が小さく、SMA5とSMA20が交錯しており明確なトレンドが出ていないため様子見。 |
| 12/08 23:14 | ⚪ HOLD | 7,660,000 | 0.00 | 49,958.67 | 0.72 | 含み益0.187%で利確目標未達。SMA5>SMA20、価格もSMA5上でRSI50.88と中立のため、利確・損切り基準まで保有を継続。 |
| 12/08 23:08 | ⚪ HOLD | 7,638,268 | 0.00 | 49,868.65 | 0.65 | [gemini-3.5-flash-lite] 含み損がわずかで、SMA5がSMA20を下回り始めたもののトレンドが明確に崩れていないため様子見。 |
| 12/08 23:07 | ⚪ HOLD | 7,664,718 | 0.00 | 49,962.12 | 0.80 | [gemini-3.5-flash] SMA5がSMA20を上回り上昇トレンド継続中。目標利確ライン（+0.5%以上）に未到達のため保持。 |
| 12/08 22:52 | ⚪ HOLD | 7,663,177 | 0.00 | 49,998.18 | 0.65 | [gemini-3.5-flash-lite] 含み益が目標の0.5%未満であり、RSIやSMAは安定しているためポジションを維持します。 |
| 12/08 22:47 | ⚪ HOLD | 7,670,000 | 0.00 | 50,027.55 | 0.65 | [gemini-3.5-flash-lite] 含み益は出ていますが目標の0.5%に未達であり、SMA5がSMA20を下回っているためモメンタムの様子を見ます。 |
| 12/08 22:41 | ⚪ HOLD | 7,661,526 | 0.00 | 49,976.86 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、SMA5がSMA20を下回っているため、利益確定の条件に達しておらず様子見。 |
| 12/08 22:39 | 🟢 BUY | 7,636,502 | 59.84 | 49,795.45 | 0.68 | [gemini-3.5-flash] 7612895円からの底打ち反発を確認。直近足でSMA5を上回り短期上昇モメンタムが発生したためBUY。 |
| 12/08 18:56 | 🔴 SELL | 7,638,472 | 59.91 | 49,865.22 | 0.72 | SMA5がSMA20を下抜け、終値も連続下落しており短期トレンド崩壊と判断し損切り。 |
| 12/08 18:50 | ⚪ HOLD | 7,663,633 | 0.00 | 50,077.33 | 0.70 | [gemini-3.5-flash] 含み益+0.179%で目標+0.5%未達、且つSMA5>SMA20を維持中のため保持。既存SL/TP設定で様子見。 |
| 12/08 18:46 | ⚪ HOLD | 7,686,999 | 0.00 | 50,229.56 | 0.72 | 含み益+0.485%で利確基準未達。SMA5>SMA20の上昇基調は維持しRSIも58.7と過熱感なし。直近足は下ヒゲ陽線でサポート確認のためHOLD。 |
| 12/08 16:30 | 🟢 BUY | 7,640,749 | 60.00 | 49,929.50 | 0.75 | [gemini-3.5-flash-lite] SMA5がSMA20を上回り、直近キャンドルで上昇モメンタムが確認されたため押し目買い。 |
| 12/08 16:30 | ⚪ HOLD | 7,610,319 | 0.00 | 50,000.00 | 0.50 | [gemini-3.5-flash-lite] SMA5がSMA20を下回っており明確な上昇トレンドが確認できないため、一旦様子見します。 |
| 12/08 16:24 | ⚪ HOLD | 7,596,854 | 0.00 | 50,000.00 | 0.65 | [gemini-3.5-flash-lite] SMA5がSMA20を下回っており短期的な下落トレンド中のため、様子見します。 |
| 12/08 16:19 | ⚪ HOLD | 7,593,450 | 0.00 | 50,000.00 | 0.65 | [gemini-3.5-flash] SMA5<SMA20の下降トレンド中で直近足も下落が加速。RSI39.56で下げ止まり未確認のため静観。 |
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
