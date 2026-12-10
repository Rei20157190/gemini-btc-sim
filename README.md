# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 09:29:47 JST` / 状態更新: `2026-12-10 09:28:30 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,147.31 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,852.69 円（-3.71%）** |
| **最新 BTC/JPY 価格** | 8,089,411 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00595282 BTC |
| **平均取得単価** | 8,107,941 円 |
| **損切り / 利確ライン** | 8,049,000 円 / 8,180,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 38 / 37 / 494（監視ログ 8319 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 09:28 | ⚪ HOLD | 8,076,134 | 0.00 | 48,128.84 | 0.65 | [gemini-3.5-flash-lite] 1hは上昇トレンドだが5分足ではSMA5<SMA20かつMACD負圏で軟調。含み損(-0.39%)だがトレンド崩壊の明確な条件には至らず様子見。 |
| 12/10 09:25 | ⚪ HOLD | 8,076,584 | 0.00 | 48,080.75 | 0.65 | [gemini-3.5-flash-lite] 1時間足上昇トレンド中だが5分足のモメンタム低下・SMA下回りを考慮し、含み損だが様子見を継続する。 |
| 12/10 09:22 | ⚪ HOLD | 8,081,952 | 0.00 | 48,103.60 | 0.60 | [gemini-3.5-flash-lite] 1時間足はUPTRENDですが5分足はSMA5<SMA20で下落優勢。含み損中ですが損切ライン未達のためHOLD。 |
| 12/10 09:19 | ⚪ HOLD | 8,095,726 | 0.00 | 48,197.02 | 0.65 | [gemini-3.5-flash-lite] 含み損小幅かつ1時間足は上昇トレンドのため現状はポジションを維持し様子見。 |
| 12/10 09:15 | ⚪ HOLD | 8,090,001 | 0.00 | 48,158.31 | 0.60 | [gemini-3.5-flash-lite] 含み損益率は-0.22%で利益確定・損切りの条件を満たさず、1時間足は上値指向だが5分足のモメンタムが弱いためHOLD。 |
| 12/10 09:12 | ⚪ HOLD | 8,107,915 | 0.00 | 48,249.06 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足のSMA5<SMA20かつMACDヒストグラムがマイナスで勢いが弱いため、現状はポジションを維持して様子見。 |
| 12/10 09:09 | ⚪ HOLD | 8,090,716 | 0.00 | 48,177.08 | 0.65 | [gemini-3.5-flash-lite] 含み損益が小さくモメンタムが弱いため、上位足トレンド継続を前提に現状はHOLDして様子見します。 |
| 12/10 09:06 | ⚪ HOLD | 8,100,000 | 0.00 | 48,217.86 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足の短期は弱含み。含み損が浅く、損切・利確ライン内であるためホールド。 |
| 12/10 09:03 | 🟢 BUY | 8,098,211 | 57.92 | 48,188.36 | 0.70 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドで5分足のRSIも落ち着いており、押し目買いの好機と判断。 |
| 12/10 09:01 | ⚪ HOLD | 8,125,000 | 0.00 | 48,265.08 | 0.50 | [gemini-3.5-flash-lite] 1時間足トレンドは上向きですが、出来高比率が低く、足元の5分足モメンタムが弱含んでいるため様子見します。 |
| 12/10 08:58 | ⚪ HOLD | 8,130,000 | 0.00 | 48,265.08 | 0.50 | [gemini-3.5-flash-lite] 1時間足上昇トレンド中だが、5分足の出来高比率が低く勢いが弱いため様子見する。 |
| 12/10 08:55 | ⚪ HOLD | 8,135,750 | 0.00 | 48,265.08 | 0.60 | [gemini-3.5-flash-lite] 1h足は上昇トレンドだが、5分足のRSIとボリンジャーバンドが中位にあり勢いが弱いため、様子見。 |
| 12/10 08:52 | ⚪ HOLD | 8,144,898 | 0.00 | 48,265.08 | 0.70 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、ボリンジャーバンド位置が86.5%と高く買われすぎ圏にあり、ボリュームも低いため様子見。 |
| 12/10 08:48 | ⚪ HOLD | 8,148,694 | 0.00 | 48,265.08 | 0.70 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですがボリンジャーバンド上限（96.7%）付近かつRSI高めで買われすぎのためHOLDします。 |
| 12/10 08:45 | ⚪ HOLD | 8,150,929 | 0.00 | 48,265.08 | 0.70 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですが、RSI14が67.48と高くボリンジャーバンド上限を超過(103.1%)しているため新規買いを控えHOLDとします。 |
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
