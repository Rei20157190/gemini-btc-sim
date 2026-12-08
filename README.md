# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-09 07:58:45 JST` / 状態更新: `2026-12-09 07:56:16 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,109.33 円** |
| **損益（初期 50,000 円比）** | 📉 **-890.67 円（-1.78%）** |
| **最新 BTC/JPY 価格** | 7,637,404 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00643011 BTC |
| **平均取得単価** | 7,658,420 円 |
| **損切り / 利確ライン** | 7,575,000 円 / 7,720,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 8 / 7 / 104（監視ログ 1840 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/09 07:56 | ⚪ HOLD | 7,630,671 | 0.00 | 49,088.07 | 0.60 | [gemini-3.5-flash-lite] 含み損が規定の利益確定・損切ラインに達しておらず、トレンドも方向感を欠いているため現状維持します。 |
| 12/09 07:51 | ⚪ HOLD | 7,639,866 | 0.00 | 49,099.06 | 0.60 | [gemini-3.5-flash-lite] 含み損がマイナス圏にありますが、SMA5とSMA20の位置関係は保たれておりRSIも中立的なため様子見します。 |
| 12/09 07:45 | ⚪ HOLD | 7,641,239 | 0.00 | 49,134.01 | 0.65 | [gemini-3.5-flash-lite] 含み損が許容範囲内であり、SMA5>SMA20で短期上昇トレンドが継続しているため様子見。 |
| 12/09 07:39 | ⚪ HOLD | 7,637,661 | 0.00 | 49,085.07 | 0.65 | [gemini-3.5-flash-lite] 含み損が続いていますがSMA5>SMA20でトレンド継続中のため、設定済みの損切りと利確ラインの範囲内で様子見します。 |
| 12/09 07:33 | ⚪ HOLD | 7,646,681 | 0.00 | 49,170.00 | 0.65 | [gemini-3.5-flash-lite] 含み損益が基準に達しておらず、SMA5がSMA20付近で推移しているため、モメンタムの方向性を慎重に見極めるためHOLD。 |
| 12/09 07:31 | ⚪ HOLD | 7,623,748 | 0.00 | 49,018.14 | 0.65 | [gemini-3.5-flash-lite] 含み損がマイナス0.45%であり損切り条件や利食い条件に達していないため、様子見を継続します。 |
| 12/09 07:26 | ⚪ HOLD | 7,612,230 | 0.00 | 48,963.52 | 0.60 | [gemini-3.5-flash-lite] 含み損が約0.6%で推移しており、トレンドやモメンタムの方向性が明確ではないため様子見。 |
| 12/09 07:21 | ⚪ HOLD | 7,623,255 | 0.00 | 49,011.02 | 0.50 | [gemini-3.5-flash-lite] 含み損が許容範囲内であり、SMA5とSMA20が収斂中で明確なトレンドが出ていないため様子見。 |
| 12/09 07:15 | ⚪ HOLD | 7,616,541 | 0.00 | 49,022.70 | 0.60 | [gemini-3.5-flash-lite] 含み損は出ていますがSMA5がSMA20の下方にあり、トレンド継続と反発の兆しを見極めるためHOLD。 |
| 12/09 07:11 | ⚪ HOLD | 7,611,225 | 0.00 | 48,938.52 | 0.65 | [gemini-3.5-flash-lite] 含み損が約0.62%ですが、SMA5がSMA20を下回っており明確なトレンド崩壊とは言えず様子見。 |
| 12/09 07:06 | ⚪ HOLD | 7,608,934 | 0.00 | 48,925.24 | 0.60 | [gemini-3.5-flash-lite] 含み損が拡大中ですがSMA5<SMA20で下落トレンド継続中。自動ストップロスに任せて様子見。 |
| 12/09 07:01 | ⚪ HOLD | 7,620,000 | 0.00 | 48,986.02 | 0.60 | [gemini-3.5-flash-lite] SMA5はSMA5を下回っており下落傾向だが含み損が約-0.5%でロスカット水準には達していないためホールドする。 |
| 12/09 06:56 | ⚪ HOLD | 7,625,001 | 0.00 | 49,029.59 | 0.60 | [gemini-3.5-flash-lite] 含み損が拡大中ですが、SMA5がSMA20を下回るもののRSIは中立圏であり明確なトレンド崩壊ではないため様子見。 |
| 12/09 06:50 | ⚪ HOLD | 7,629,917 | 0.00 | 49,046.57 | 0.60 | [gemini-3.5-flash-lite] 含み損が続いていますが、SMA5とSMA20の間で推移しており明確なトレンド崩壊ではないため様子見します。 |
| 12/09 06:45 | ⚪ HOLD | 7,640,072 | 0.00 | 49,112.36 | 0.60 | [gemini-3.5-flash-lite] 含み損が微小でSMA5とSMA20の間で推移しており、明確なトレンド崩壊や利益確定条件を満たさないため保持します。 |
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
