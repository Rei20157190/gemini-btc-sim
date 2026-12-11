# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-12 08:59:45 JST` / 状態更新: `2026-12-12 08:45:46 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,542.36 円** |
| **損益（初期 50,000 円比）** | 📉 **-457.64 円（-0.92%）** |
| **最新 BTC/JPY 価格** | 7,590,001 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00652732 BTC |
| **平均取得単価** | 7,570,477 円 |
| **損切り / 利確ライン** | 7,450,000 円 / 7,650,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 2 / 1 / 141（監視ログ 10743 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/12 08:45 | ⚪ HOLD | 7,585,734 | 0.00 | 49,514.51 | 0.80 | [gemini-3.5-flash-lite] 保有中で含み益が+0.20%と目標未達。1時間足はサイドウェイズかつMACD好転中のため利食いせずホールド。 |
| 12/12 08:30 | ⚪ HOLD | 7,577,967 | 0.00 | 49,471.71 | 0.85 | [gemini-3.5-flash-lite] 利益確定ラインに達しておらず勢いも継続中。含み益は小さいがルールに従いホールドし利を伸ばす。 |
| 12/12 08:15 | ⚪ HOLD | 7,573,265 | 0.00 | 49,408.82 | 0.80 | [gemini-3.5-flash-lite] BTCを保有中。利益率がまだ小さく、トレンドやモメンタムに大きな崩れはないため、利益を伸ばすためにHOLDします。 |
| 12/12 08:01 | ⚪ HOLD | 7,559,559 | 0.00 | 49,356.51 | 0.85 | [gemini-3.5-flash-lite] BTCを保有中。含み損は軽微であり利益確定条件やトレンド転換を満たしていないためホールドを継続する。 |
| 12/12 07:45 | ⚪ HOLD | 7,559,122 | 0.00 | 49,323.85 | 0.80 | [gemini-3.5-flash-lite] 含み損小幅(-0.15%)であり、トレンドも継続中なため、利益確定条件未達かつパニック売りせずホールドする。 |
| 12/12 07:31 | 🟢 BUY | 7,561,392 | 59.30 | 49,339.44 | 0.75 | [gemini-3.5-flash-lite] 1時間足はサイドウェイズで1h MACDヒストグラムが正。15分足のSMA5>SMA20、RSI14=54.5、MACDも正でモメンタム確認。新規買い。 |
| 12/12 07:15 | ⚪ HOLD | 7,529,021 | 0.00 | 49,414.89 | 0.75 | [gemini-3.5-flash-lite] 1時間足がサイドウェイズであり、15分足のMACDヒストグラムがマイナス圏で推移しているため条件を満たさず待機。 |
| 12/12 07:01 | ⚪ HOLD | 7,542,277 | 0.00 | 49,414.89 | 0.80 | [gemini-3.5-flash-lite] 15分足のMACDヒストグラムが負であり、SMA5<SMA20のため買い条件を満たさず様子見します。 |
| 12/12 06:45 | ⚪ HOLD | 7,540,453 | 0.00 | 49,414.89 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが15分足MACDヒストグラムが負のため買い条件未達。様子見。 |
| 12/12 06:30 | ⚪ HOLD | 7,544,599 | 0.00 | 49,414.89 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、15分足のMACDヒストグラムがマイナスでありモメンタム未確認のためホールドします。 |
| 12/12 06:15 | ⚪ HOLD | 7,551,656 | 0.00 | 49,414.89 | 0.70 | [gemini-3.5-flash-lite] 15分足のMACDヒストグラムがマイナスであり、1時間足のトレンドは上向きですが買い条件が完全に揃っていないため見送り。 |
| 12/12 06:10 | ⚪ HOLD | 7,545,116 | 0.00 | 49,414.89 | 0.85 | [gemini-3.5-flash] 1時間足は上昇トレンド維持も、15分足でSMA5<SMA20かつMACDヒストグラムが陰転中のため、短期的な押し目完了と上昇モメンタムの再開を確認できるまで静観。 |
| 12/12 06:01 | ⚪ HOLD | 7,499,074 | 0.00 | 49,414.89 | 0.85 | [gemini-3.5-flash-lite] 1時間足がサイドウェイズであり、15分足のMACDヒストグラムがマイナスかつSMA5<SMA20のため買い条件を満たさない |
| 12/12 05:45 | ⚪ HOLD | 7,526,281 | 0.00 | 49,414.89 | 0.80 | [gemini-3.5-flash-lite] 1時間足がSIDEWAYSであり、15分足のMACDヒストグラムがマイナスのため条件を満たさず見送り。 |
| 12/12 05:30 | ⚪ HOLD | 7,515,117 | 0.00 | 49,414.89 | 0.80 | [gemini-3.5-flash-lite] 15分足のMACDヒストグラムが負であり、SMA5<SMA20かつトレンドがサイドウェイズのため、買い条件を満たさず様子見します。 |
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
