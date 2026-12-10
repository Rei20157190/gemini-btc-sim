# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 23:45:04 JST` / 状態更新: `2026-12-10 23:45:03 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,211.78 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,788.22 円（-7.58%）** |
| **最新 BTC/JPY 価格** | 7,785,424 円 |
| **現金残高（JPY）** | 46,211.78 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 49 / 49 / 773（監視ログ 13027 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 23:45 | ⚪ HOLD | 7,785,424 | 0.00 | 46,211.78 | 0.80 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で、RSIも中立かつMACDヒストグラムが陰性のため、様子見（HOLD）とします。 |
| 12/10 23:43 | ⚪ HOLD | 7,809,897 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、RSIやボリンジャーバンドが過売状態に達していないため、慎重に様子見する。 |
| 12/10 23:40 | ⚪ HOLD | 7,792,518 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントRENDであり、明確な売られ過ぎ・反転サインが見られないため慎重に様子見。 |
| 12/10 23:37 | ⚪ HOLD | 7,790,481 | 0.00 | 46,211.78 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、明確なオーバーソールドからの反転シグナルが未確認のため様子見。 |
| 12/10 23:34 | ⚪ HOLD | 7,799,065 | 0.00 | 46,211.78 | 0.75 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、ネガティブなニュースもあるため現金ポジションを維持し様子見する。 |
| 12/10 23:33 | ⚪ HOLD | 7,822,831 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントRENDであり、現金保有中のため慎重姿勢を維持し見送ります。 |
| 12/10 23:31 | ⚪ HOLD | 7,843,973 | 0.00 | 46,211.78 | 0.75 | [gemini-3.5-flash-lite] 上位足がダウントレンドでボリンジャーバンドの上限（位置94.7%）に達しており、買い条件を満たさないため様子見。 |
| 12/10 23:27 | ⚪ HOLD | 7,804,092 | 0.00 | 46,211.78 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントトレンドであり、現金保有中のため慎重姿勢を維持しHOLDとする。 |
| 12/10 23:23 | ⚪ HOLD | 7,812,831 | 0.00 | 46,211.78 | 0.60 | [gemini-3.5-flash-lite] 1時間足はDOWNTRENDであり、ルールに従い慎重にポジション非保有を維持します。 |
| 12/10 23:20 | ⚪ HOLD | 7,812,529 | 0.00 | 46,211.78 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントトレンドかつタカ派的なFedの懸念があり、慎重を期すため様子見する。 |
| 12/10 23:19 | ⚪ HOLD | 7,792,885 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、出来高も低調なため慎重に様子見します。 |
| 12/10 23:16 | ⚪ HOLD | 7,796,314 | 0.00 | 46,211.78 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、MACDヒストグラムがマイナスでボリュームも低いため、慎重に様子見します。 |
| 12/10 23:13 | ⚪ HOLD | 7,786,706 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントRENDであり、5分足のボリュームも低調なため慎重に様子見します。 |
| 12/10 23:10 | ⚪ HOLD | 7,794,348 | 0.00 | 46,211.78 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントRENDであり、ボリュームも低調なため様子見。 |
| 12/10 23:07 | ⚪ HOLD | 7,792,506 | 0.00 | 46,211.78 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、マクロ方向が不鮮明なためキャッシュを保持して様子見します。 |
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
