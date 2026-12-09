# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 06:29:52 JST` / 状態更新: `2026-12-10 06:28:36 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,612.20 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,387.80 円（-2.78%）** |
| **最新 BTC/JPY 価格** | 8,078,356 円 |
| **現金残高（JPY）** | 48,612.20 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 34 / 34 / 436（監視ログ 7309 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 06:28 | ⚪ HOLD | 8,079,719 | 0.00 | 48,612.20 | 0.60 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが直近5分の出来高が極端に低く、様子見とします。 |
| 12/10 06:25 | ⚪ HOLD | 8,089,609 | 0.00 | 48,612.20 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足のボリンジャーバンド位置が80%に達し、ボリューム比率も低いため様子見。 |
| 12/10 06:22 | ⚪ HOLD | 8,092,172 | 0.00 | 48,612.20 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、ボリンジャーバンドposition_pctが84.5%と高く買われ過ぎ圏に近いため、新規買いは見送りHOLDとします。 |
| 12/10 06:19 | ⚪ HOLD | 8,103,827 | 0.00 | 48,612.20 | 0.80 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、5分足のボリンジャーバンド位置が97%を超え過熱感があるため様子見します。 |
| 12/10 06:15 | ⚪ HOLD | 8,107,419 | 0.00 | 48,612.20 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド上限付近かつ位置率が99%超と過熱気味のため、新規買いを控え様子見とします。 |
| 12/10 06:14 | ⚪ HOLD | 8,081,888 | 0.00 | 48,612.20 | 0.70 | [gemini-3.5-flash-lite] 上位足はUPTRENDだがボリンジャーバンド位置が85.7%と高く、出来高も弱いため新規買いは見送り様子見。 |
| 12/10 06:10 | ⚪ HOLD | 8,095,770 | 0.00 | 48,612.20 | 0.70 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですがボリンジャーバンド位置が95.3%と高く加熱気味であり、直近の出来高も低調なため様子見。 |
| 12/10 06:07 | ⚪ HOLD | 8,083,695 | 0.00 | 48,612.20 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、5分足ボリンジャーバンドのポジションが91.2%と高く過熱感があるためHOLDします。 |
| 12/10 06:04 | ⚪ HOLD | 8,080,139 | 0.00 | 48,612.20 | 0.70 | [gemini-3.5-flash-lite] 1h上昇トレンド継続中ですが、5分足のボリンジャーバンド位置が93.3%と高く過熱感があるため押し目待ちのHOLD。 |
| 12/10 06:01 | 🔴 SELL | 8,079,114 | 58.40 | 48,612.20 | 0.85 | [gemini-3.5-flash-lite] 含み益が0.43%を超え、ボリンジャーバンド上限近傍(96.8%)に達したため利益確定の売り。 |
| 12/10 05:57 | ⚪ HOLD | 8,063,364 | 0.00 | 48,564.35 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、ボリンジャーバンド上限付近で利確条件に満たず様子見する。 |
| 12/10 05:54 | ⚪ HOLD | 8,064,064 | 0.00 | 48,570.02 | 0.65 | [gemini-3.5-flash-lite] 1hは上昇トレンド継続中ですが、BB上限付近(87.9%)で利食い基準(0.5%)に未達のため保有を継続します。 |
| 12/10 05:50 | ⚪ HOLD | 8,047,529 | 0.00 | 48,470.37 | 0.65 | [gemini-3.5-flash-lite] 含み損益率が条件未達かつトレンドやモメンタムに明確な破綻がないためポジションを維持します。 |
| 12/10 05:47 | 🟢 BUY | 8,040,303 | 58.19 | 48,427.10 | 0.70 | [gemini-3.5-flash-lite] 1時間足はUPTRENDで、5分足もSMA5>SMA20かつMACDヒストグラムがプラス圏で推移しているため、押し目買いを狙います。 |
| 12/10 05:46 | ⚪ HOLD | 8,067,072 | 0.00 | 48,494.98 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですがボリンジャーバンド位置が91.7%と高く、出来高が極端に低いためBUYを見送りHOLDとします。 |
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
