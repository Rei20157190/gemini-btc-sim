# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 02:15:16 JST` / 状態更新: `2026-12-10 02:14:31 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,327.63 円** |
| **損益（初期 50,000 円比）** | 📉 **-672.37 円（-1.34%）** |
| **最新 BTC/JPY 価格** | 8,215,561 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00600830 BTC |
| **平均取得単価** | 8,184,540 円 |
| **損切り / 利確ライン** | 8,118,000 円 / 8,275,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 25 / 24 / 342（監視ログ 5925 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 02:14 | ⚪ HOLD | 8,214,621 | 0.00 | 49,318.90 | 0.70 | [gemini-3.5-flash-lite] ボリンジャーバンド上限超過かつMACDヒストグラムがマイナスですが、未実現利益が0.5%未満のためHOLDします。 |
| 12/10 02:11 | ⚪ HOLD | 8,203,506 | 0.00 | 49,316.00 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドだが、ボリンジャーバンド上限近辺(98.3%)かつMACDヒストグラムがマイナスへ転換しており、利益確定の条件に未達のためHOLD。 |
| 12/10 02:08 | ⚪ HOLD | 8,200,000 | 0.00 | 49,255.86 | 0.70 | [gemini-3.5-flash-lite] 1時間足上昇トレンド中だが、5分足ボリンジャーバンド上限近辺（95.9%）でMACDヒストグラムがマイナス転換しており、利益確定条件（unrealized_pnl_pct >= 0.5%）に未達のためHOLDします。 |
| 12/10 02:05 | ⚪ HOLD | 8,192,670 | 0.00 | 49,196.10 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド上限近辺(90.6%)に達しているが、利益率が0.099%と条件未満のためHOLD継続。 |
| 12/10 02:01 | ⚪ HOLD | 8,165,724 | 0.00 | 49,048.98 | 0.70 | [gemini-3.5-flash-lite] 1時間足の上昇トレンドを維持する一方、5分足は短期的に調整中。含み損が浅くトレンド崩壊もないためHOLD。 |
| 12/10 01:59 | ⚪ HOLD | 8,175,475 | 0.00 | 49,117.64 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、MACDヒストグラムがマイナスかつ損益率が-0.11%のため様子見を継続します。 |
| 12/10 01:56 | ⚪ HOLD | 8,176,447 | 0.00 | 49,097.41 | 0.85 | [gemini-3.5-flash] 1時間足は上昇トレンドを維持。5分足もSMA5>SMA20であり、利確・損切りの条件を満たさないため静観。 |
| 12/10 01:53 | ⚪ HOLD | 8,185,793 | 0.00 | 49,194.73 | 0.70 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、5分足MACDヒストグラムがマイナスでモメンタムが弱いためHOLDします。 |
| 12/10 01:49 | ⚪ HOLD | 8,184,720 | 0.00 | 49,124.56 | 0.70 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが、5分足のMACDヒストグラムが負であり、利益確定条件の未達およびトレンド継続中のためHOLD。 |
| 12/10 01:46 | ⚪ HOLD | 8,178,337 | 0.00 | 49,103.80 | 0.70 | [gemini-3.5-flash-lite] 1h上昇トレンド継続も、5分足MACDヒストグラムがマイナスで勢いが鈍化しているため様子見する。 |
| 12/10 01:43 | 🟢 BUY | 8,174,719 | 59.01 | 49,095.96 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンド、5分足はSMA5>SMA20で押し目買い条件を満たすためエントリー。 |
| 12/10 01:40 | ⚪ HOLD | 8,184,201 | 0.00 | 49,175.13 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足MACDヒストグラムがマイナスでボリュームも低いため様子見。 |
| 12/10 01:37 | ⚪ HOLD | 8,174,929 | 0.00 | 49,175.13 | 0.65 | [gemini-3.5-flash-lite] 1時間足はUPTRENDだが5分足のMACDヒストグラムがマイナスであり、出来高も弱いため様子見します。 |
| 12/10 01:34 | ⚪ HOLD | 8,191,835 | 0.00 | 49,175.13 | 0.80 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですが5分足ボリンジャーバンド上限付近(96.1%)かつMACDヒストグラムがマイナスで買いシグナルに適さないため |
| 12/10 01:31 | ⚪ HOLD | 8,179,352 | 0.00 | 49,175.13 | 0.75 | [gemini-3.5-flash] 1時間足は上昇トレンドだが1時間RSI(78.33)が買われ過ぎ。5分足MACD陰転かつ出来高比率が極端に低いため見送り。 |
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
