# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 20:59:47 JST` / 状態更新: `2026-12-10 20:58:46 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,007.82 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,992.18 円（-7.98%）** |
| **最新 BTC/JPY 価格** | 7,785,851 円 |
| **現金残高（JPY）** | 46,007.82 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 48 / 48 / 718（監視ログ 12188 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 20:58 | ⚪ HOLD | 7,784,002 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、RSIやボリンジャーバンドの位置からオーバーソルドの逆張り条件を満たさないため見送り。 |
| 12/10 20:55 | ⚪ HOLD | 7,774,000 | 0.00 | 46,007.82 | 0.85 | [gemini-3.5-flash] 1時間足が下降トレンド中であり、5分足でも明確な売られ過ぎからの反発サインが見られないため、静観を選択。 |
| 12/10 20:52 | ⚪ HOLD | 7,772,837 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、出来高も低いため様子見。 |
| 12/10 20:48 | ⚪ HOLD | 7,772,261 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、ボリュームも低調なため、新規の買いは見送り様子見とする。 |
| 12/10 20:45 | ⚪ HOLD | 7,773,704 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレーント中で、ボリュームも低いため慎重に様子見。キャッシュ保持。 |
| 12/10 20:44 | ⚪ HOLD | 7,776,004 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 上位足はダウントトレンドであり、直近の出来高も低調なため慎重に様子見する。 |
| 12/10 20:40 | ⚪ HOLD | 7,774,649 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、かつ出来高比率が低く明確な押し目買いの優位性がないため見送り。 |
| 12/10 20:37 | ⚪ HOLD | 7,775,926 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントトレンド中で5分足はボリンジャーバンド上限付近かつRSI高めのため、新規買いは見送り様子見。 |
| 12/10 20:34 | ⚪ HOLD | 7,780,487 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足はDOWNTRENDであり、ボリンジャー位置も87.7%と高いため、新規買いは見送り様子見。 |
| 12/10 20:31 | ⚪ HOLD | 7,785,851 | 0.00 | 46,007.82 | 0.80 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ボリンジャーバンド上限付近かつ位置率91.4%と買われ過ぎのため新規買は見送り。 |
| 12/10 20:27 | ⚪ HOLD | 7,780,593 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントRENDであり、5分足ボリンジャーバンド位置が92.9%と高いため新規BUYは見送りHOLD。 |
| 12/10 20:24 | ⚪ HOLD | 7,787,672 | 0.00 | 46,007.82 | 0.85 | [gemini-3.5-flash-lite] 上位足はダウントレンド中で、RSIやボリンジャーバンド上抜けと過熱感があるため、キャッシュ保有で様子見。 |
| 12/10 20:21 | ⚪ HOLD | 7,781,867 | 0.00 | 46,007.82 | 0.85 | [gemini-3.5-flash] 1時間足が下降トレンドであり、5分足のRSI(64.65)やBB位置(99.3%)も買われ過ぎ水準のため見送り。 |
| 12/10 20:18 | ⚪ HOLD | 7,762,049 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 上位足は下降トレンドであり、ボリンジャーバンドの上限付近かつポジション率92.8%のため新規買いは見送り様子見。 |
| 12/10 20:15 | ⚪ HOLD | 7,772,230 | 0.00 | 46,007.82 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、5分足ボリンジャーバンドの上限超え（position_pct>100%）のため新規買いは見送りHOLDする。 |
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
