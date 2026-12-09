# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 03:44:56 JST` / 状態更新: `2026-12-10 03:43:41 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,307.51 円** |
| **損益（初期 50,000 円比）** | 📉 **-692.49 円（-1.38%）** |
| **最新 BTC/JPY 価格** | 8,182,857 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00602634 BTC |
| **平均取得単価** | 8,206,218 円 |
| **損切り / 利確ライン** | 8,148,000 円 / 8,275,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 27 / 26 / 367（監視ログ 6397 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 03:43 | ⚪ HOLD | 8,187,282 | 0.00 | 49,335.31 | 0.65 | [gemini-3.5-flash-lite] 含み損小幅だが、5分足のモメンタム低下とMACDヒストグラムのマイナス推移のため、現在はHOLDを維持。 |
| 12/10 03:40 | ⚪ HOLD | 8,182,816 | 0.00 | 49,328.77 | 0.60 | [gemini-3.5-flash-lite] 含み損が小さく、1時間足は上昇トレンドのため、様子見してホールドを継続。 |
| 12/10 03:37 | ⚪ HOLD | 8,200,001 | 0.00 | 49,415.99 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですがMACDヒストグラムがマイナスへ転じており、含み損小幅のためホールドして様子見します。 |
| 12/10 03:34 | ⚪ HOLD | 8,202,325 | 0.00 | 49,430.00 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足のMACDヒストグラムが負であり、含み損も小幅なため様子見。 |
| 12/10 03:31 | ⚪ HOLD | 8,197,980 | 0.00 | 49,408.46 | 0.70 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが、含み損が浅く、5分足のMACDヒストグラムがマイナスでモメンタムが弱いためHOLDします。 |
| 12/10 03:28 | ⚪ HOLD | 8,182,857 | 0.00 | 49,312.67 | 0.60 | [gemini-3.5-flash-lite] 含み損が約0.28%でロスカット条件および利益確定条件のいずれも満たしていないため、ポジションを維持します。 |
| 12/10 03:25 | ⚪ HOLD | 8,183,029 | 0.00 | 49,312.67 | 0.60 | [gemini-3.5-flash-lite] 含み損が浅く、5分足はSMA5とSMA20が接近しMACDヒストグラムが負で勢いが弱いため様子見します。 |
| 12/10 03:22 | ⚪ HOLD | 8,193,604 | 0.00 | 49,377.44 | 0.60 | [gemini-3.5-flash-lite] 1h足は上昇トレンドですが、5分足MACDヒストグラムがマイナスで勢いがやや弱まっているため、ポジションを維持して様子見します。 |
| 12/10 03:19 | ⚪ HOLD | 8,193,603 | 0.00 | 49,388.91 | 0.75 | [gemini-3.5-flash] 1時間足は強い上昇トレンドを維持。5分足SMA5>SMA20を保っており、ストップロス未到達のため静観しHOLD継続。 |
| 12/10 03:15 | ⚪ HOLD | 8,197,173 | 0.00 | 49,398.95 | 0.65 | [gemini-3.5-flash-lite] 含み損小幅かつ1時間足は上昇トレンド継続中だが、MACDヒストグラムがマイナスでモメンタム低下中のため様子見 |
| 12/10 03:12 | ⚪ HOLD | 8,200,000 | 0.00 | 49,415.99 | 0.70 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、MACDヒストグラムのマイナスや利益率がターゲットに達していないため、保有を継続します。 |
| 12/10 03:09 | ⚪ HOLD | 8,200,391 | 0.00 | 49,429.91 | 0.70 | [gemini-3.5-flash-lite] 含み損が浅く、1時間足は上昇トレンド継続中でSMA5>SMA20のため、現状はホールドして様子を見る。 |
| 12/10 03:01 | 🟢 BUY | 8,196,371 | 59.34 | 49,384.24 | 0.70 | [gemini-3.5-flash-lite] 1hは上昇トレンド継続中で5分足はSMA5>SMA20。MACDヒストグラムのマイナス縮小と押し目買いの好機。 |
| 12/10 02:58 | ⚪ HOLD | 8,198,358 | 0.00 | 49,453.44 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足の出来高が極端に少なくMACDヒストグラムがマイナス圏のため様子見。 |
| 12/10 02:55 | ⚪ HOLD | 8,185,001 | 0.00 | 49,453.44 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足のボリュームが低くモメンタムが不鮮明なため、現在のところ見送り。 |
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
