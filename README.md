# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 18:28:46 JST` / 状態更新: `2026-12-09 18:25:02 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,255.17 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,744.83 円（-3.49%）** |
| **最新 BTC/JPY 価格** | 7,777,991 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00620196 BTC |
| **平均取得単価** | 7,815,515 円 |
| **損切り / 利確ライン** | 7,750,000 円 / 7,886,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 18 / 17 / 221（監視ログ 4060 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 18:25 | ⚪ HOLD | 7,788,410 | 0.00 | 48,302.09 | 0.65 | [gemini-3.5-flash] SMA5はSMA20の上に位置しておりデッドクロス未確定。ストップロスラインにも達していないためHOLDを維持。 |
| 12/09 18:19 | 🟢 BUY | 7,806,136 | 58.17 | 48,398.38 | 0.68 | [gemini-4-hydrogen] SMA5がSMA20を上回り上昇基調、RSI14も59.74で過熱感なし。押し目形成と判断し買いエントリー。 |
| 12/09 18:17 | 🔴 SELL | 7,833,129 | 58.24 | 48,471.52 | 0.74 | [gemini-4-hydrogen] 含み益が0.52%に達しRSI14も65.54と過熱圏に近づいたため、直近高値圏で利益確定のSELLを選択。 |
| 12/09 18:15 | ⚪ HOLD | 7,809,970 | 0.00 | 48,434.72 | 0.65 | [gemini-3.5-flash-lite] 含み益は0.19%で利益確定ライン（0.5%）に未達であり、SMA5とSMA20の上昇トレンドが継続中のためHOLD。 |
| 12/09 18:11 | ⚪ HOLD | 7,817,897 | 0.00 | 48,425.58 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、モメンタムが低下しているため、利益確定条件を満たさずポジションを維持します。 |
| 12/09 18:06 | ⚪ HOLD | 7,815,000 | 0.00 | 48,393.77 | 0.65 | [gemini-3.5-flash-lite] 含み益が目標の0.5%未満であり、トレンドは緩やかで継続中なためホールドします。 |
| 12/09 18:01 | ⚪ HOLD | 7,811,052 | 0.00 | 48,385.02 | 0.65 | [gemini-3.5-flash-lite] 含み益は0.21%で目標の0.5%未満であり、SMA5を少し下回るもののまだトレンドは維持されているためHOLDします。 |
| 12/09 17:56 | ⚪ HOLD | 7,818,670 | 0.00 | 48,446.49 | 0.65 | [gemini-3.5-flash-lite] 含み益は出ているが目標の0.5%に未達であり、SMA5>SMA20の上昇トレンドが継続中のため様子見。 |
| 12/09 17:51 | ⚪ HOLD | 7,808,254 | 0.00 | 48,369.26 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.17%と目標の0.5%に達しておらず、SMA5がSMA20の上で推移し上昇モメンタムが継続中のためHOLD。 |
| 12/09 17:45 | ⚪ HOLD | 7,798,136 | 0.00 | 48,268.16 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.044%と利確ライン（0.5%以上）に達しておらず、SMA5>SMA20のトレンド継続中のためHOLD。 |
| 12/09 17:42 | ⚪ HOLD | 7,783,658 | 0.00 | 48,255.17 | 0.65 | [gemini-3.5-flash-lite] BTCを保有中ですが損益率は微マイナス(-0.14%)です。SMA5がSMA20を上回り上昇モメンタムが残るため様子見します。 |
| 12/09 17:37 | ⚪ HOLD | 7,791,772 | 0.00 | 48,222.43 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満で勢いがやや減速しているため、様子見を継続します。 |
| 12/09 17:32 | 🟢 BUY | 7,785,329 | 57.95 | 48,204.76 | 0.72 | [gemini-3.5-flash] 直近の5分足で強い反発が確認され、RSI14も60.08と過熱感なく上昇余地あり。短期上昇モメンタムに伴い買いエントリー。 |
| 12/09 17:30 | ⚪ HOLD | 7,750,000 | 0.00 | 48,291.60 | 0.60 | [gemini-3.5-flash-lite] SMA5がSMA20を下回っており、トレンドが明確ではなく、明確な買いシグナルも出ていないため様子見します。 |
| 12/09 17:26 | 🔴 SELL | 7,739,023 | 58.02 | 48,291.60 | 0.85 | [gemini-3.5-flash-lite] 含み損が拡大しSMA5がSMA20を下回るトレンド悪化のため、損失拡大を防ぐために損切りを実行します。 |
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
