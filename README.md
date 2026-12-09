# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 02:44:54 JST` / 状態更新: `2026-12-10 02:44:37 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,453.44 円** |
| **損益（初期 50,000 円比）** | 📉 **-546.56 円（-1.09%）** |
| **最新 BTC/JPY 価格** | 8,189,971 円 |
| **現金残高（JPY）** | 49,453.44 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 26 / 26 / 350（監視ログ 6091 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 02:44 | 🔴 SELL | 8,187,056 | 59.42 | 49,453.44 | 0.70 | [gemini-3.5-flash-lite] 含み益が0.49%に達し、MACDヒストグラムがマイナスへ転化するなど上値の勢いが弱まっているため利食い売りを実行。 |
| 12/10 02:41 | ⚪ HOLD | 8,188,694 | 0.00 | 49,481.52 | 0.65 | [gemini-4-hydrogen] 1時間足は上昇トレンド維持。5分足は一時下落から反発しSMA20を上抜けており、含み益+0.49%のため利確目標付近まで様子見。 |
| 12/10 02:38 | ⚪ HOLD | 8,162,026 | 0.00 | 49,369.61 | 0.70 | [gemini-3.5-flash] 1時間足は上昇トレンド継続中。5分足はSMA5<SMA20かつMACD陰転も下ヒゲ伴い反発中。含み益+0.167%で利確目標0.5%未達のため様子見。 |
| 12/10 02:35 | 🟢 BUY | 8,138,640 | 59.13 | 49,198.43 | 0.72 | [gemini-3.5-flash-lite] 1時間足上昇トレンド中、5分足はボリンジャー下限下抜け（-6.8%）とRSI35付近の売られ過ぎから逆張り買いを狙う。 |
| 12/10 02:32 | ⚪ HOLD | 8,143,629 | 0.00 | 49,279.16 | 0.72 | [gemini-4-hydrogen] 1時間足は上昇傾向だがRSI75超と過熱感があり、5分足も出来高を伴い急落中のため、下げ止まり確認まで見送り。 |
| 12/10 02:30 | ⚪ HOLD | 8,170,891 | 0.00 | 49,279.16 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足のMACDヒストグラムがマイナスでモメンタムが弱いため様子見 |
| 12/10 02:29 | ⚪ HOLD | 8,180,000 | 0.00 | 49,279.16 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足の出来高が低調でMACDヒストグラムがマイナス圏にあるため見送り。 |
| 12/10 02:25 | ⚪ HOLD | 8,194,217 | 0.00 | 49,279.16 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足MACDヒストグラムがマイナスであり、出来高も弱いためエントリーを見送り |
| 12/10 02:22 | ⚪ HOLD | 8,193,592 | 0.00 | 49,279.16 | 0.65 | [gemini-3.5-flash-lite] 1時間足上昇トレンドだが5分足MACDヒストグラムがマイナスでモメンタム弱く、様子見（HOLD）とする。 |
| 12/10 02:19 | ⚪ HOLD | 8,197,166 | 0.00 | 49,279.16 | 0.65 | [gemini-3.5-flash-lite] 1時間足はUPTRENDですが5分足MACDヒストグラムがマイナスであり、様子見します。 |
| 12/10 02:16 | 🔴 SELL | 8,211,701 | 59.21 | 49,279.16 | 0.85 | [gemini-3.5-flash-lite] ボリンジャーバンド上限（99.6%）に達しMACDヒストグラムもマイナス転換しているため、利益を確定します。 |
| 12/10 02:14 | ⚪ HOLD | 8,214,621 | 0.00 | 49,318.90 | 0.70 | [gemini-3.5-flash-lite] ボリンジャーバンド上限超過かつMACDヒストグラムがマイナスですが、未実現利益が0.5%未満のためHOLDします。 |
| 12/10 02:11 | ⚪ HOLD | 8,203,506 | 0.00 | 49,316.00 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドだが、ボリンジャーバンド上限近辺(98.3%)かつMACDヒストグラムがマイナスへ転換しており、利益確定の条件に未達のためHOLD。 |
| 12/10 02:08 | ⚪ HOLD | 8,200,000 | 0.00 | 49,255.86 | 0.70 | [gemini-3.5-flash-lite] 1時間足上昇トレンド中だが、5分足ボリンジャーバンド上限近辺（95.9%）でMACDヒストグラムがマイナス転換しており、利益確定条件（unrealized_pnl_pct >= 0.5%）に未達のためHOLDします。 |
| 12/10 02:05 | ⚪ HOLD | 8,192,670 | 0.00 | 49,196.10 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド上限近辺(90.6%)に達しているが、利益率が0.099%と条件未満のためHOLD継続。 |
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
