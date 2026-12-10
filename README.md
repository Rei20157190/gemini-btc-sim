# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 22:59:47 JST` / 状態更新: `2026-12-10 22:57:10 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **46,123.32 円** |
| **損益（初期 50,000 円比）** | 📉 **-3,876.68 円（-7.75%）** |
| **最新 BTC/JPY 価格** | 7,777,085 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593302 BTC |
| **平均取得単価** | 7,754,539 円 |
| **損切り / 利確ライン** | 7,689,000 円 / 7,830,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 49 / 48 / 757（監視ログ 12777 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 22:57 | ⚪ HOLD | 7,761,580 | 0.00 | 46,049.61 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、含み益が小さく5分足は下落一服のため、利確・損切条件を満たさずポジションを維持。 |
| 12/10 22:54 | ⚪ HOLD | 7,755,993 | 0.00 | 46,022.90 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントトレンド中でモメンタムも弱いため様子見。保有中で利確・損切ライン未達のためHOLD。 |
| 12/10 22:51 | ⚪ HOLD | 7,735,290 | 0.00 | 45,933.56 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中で、5分足もSMA5<SMA20かつMACD負だが、売却条件（利益や明確な崩壊）を満たさないためHOLD。 |
| 12/10 22:49 | ⚪ HOLD | 7,760,982 | 0.00 | 46,023.63 | 0.60 | [gemini-3.5-flash-lite] 1h足はダウントレンドだが、含み益は小さく、5分足は売られ過ぎ領域から安定を模索中。モメンタムの明確な崩れや利益確定条件（>=0.5%）に未達のためホールド。 |
| 12/10 22:45 | ⚪ HOLD | 7,764,092 | 0.00 | 46,011.06 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満であり、1時間足がダウントレンドのため様子見を継続。 |
| 12/10 22:42 | 🟢 BUY | 7,745,234 | 55.21 | 45,938.34 | 0.75 | [gemini-3.5-flash-lite] 1hはDOWNTRENDだが5分足でボリンジャーバンド下限を下回る売られ過ぎ(position_pct < 0%)となり反発を狙う。 |
| 12/10 22:42 | ⚪ HOLD | 7,724,221 | 0.00 | 46,007.82 | 0.80 | [gemini-3.5-flash-lite] 1時間足はダウントレンドで、ニュースもハト派的ではないため、5分足でボリンジャーバンド下限を下抜けていても買いは見送り。 |
| 12/10 22:40 | ⚪ HOLD | 7,765,091 | 0.00 | 46,007.82 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で5分足のボリュームも低く、逆張り基準の条件を満たさないため様子見。 |
| 12/10 22:37 | ⚪ HOLD | 7,759,176 | 0.00 | 46,007.82 | 0.60 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、キャッシュ保有時は慎重姿勢。ボリンジャー下限付近だがトレンド逆行のためHOLD。 |
| 12/10 22:34 | ⚪ HOLD | 7,762,500 | 0.00 | 46,007.82 | 0.65 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、マクロ方向が弱いためノーポジションを維持。 |
| 12/10 22:31 | ⚪ HOLD | 7,760,610 | 0.00 | 46,007.82 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントレーント中で、5分足も下落圧力が強いため様子見します。 |
| 12/10 22:29 | ⚪ HOLD | 7,828,479 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1h足はダウントレンド中で、ボリンジャーバンドの上限付近（98.3%）に達し買われ過ぎのため、新規買いは見送り様子見。 |
| 12/10 22:28 | ⚪ HOLD | 7,804,092 | 0.00 | 46,007.82 | 0.65 | [gemini-3.5-flash-lite] 上位足がダウントRENDであり、慎重姿勢を維持するためHOLDとします。 |
| 12/10 22:25 | ⚪ HOLD | 7,827,148 | 0.00 | 46,007.82 | 0.70 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、ボリンジャーバンド上限（96.9%）に達しており過熱気味なためHOLDします。 |
| 12/10 22:22 | ⚪ HOLD | 7,823,954 | 0.00 | 46,007.82 | 0.75 | [gemini-3.5-flash-lite] 1時間足がダウントRENDで、ボリンジャーバンドposition_pctが98.3%と上限付近であり、過熱感があるため様子見。 |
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
