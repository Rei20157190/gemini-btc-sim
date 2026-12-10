# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 17:59:44 JST` / 状態更新: `2026-12-10 17:58:07 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **45,589.52 円** |
| **損益（初期 50,000 円比）** | 📉 **-4,410.48 円（-8.82%）** |
| **最新 BTC/JPY 価格** | 7,680,000 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593858 BTC |
| **平均取得単価** | 7,704,671 円 |
| **損切り / 利確ライン** | 7,628,000 円 / 7,820,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 48 / 47 / 658（監視ログ 11183 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 17:58 | ⚪ HOLD | 7,673,834 | 0.00 | 45,564.52 | 0.60 | [gemini-3.5-flash-lite] 1時間足がダウントトレンドかつ5分足もSMA5<SMA20ですが、RSI14が17と超売られすぎ圏のため、損切ルールの厳格なブレイクダウン確認までは様子見。持分は保持。 |
| 12/10 17:54 | ⚪ HOLD | 7,673,076 | 0.00 | 45,577.59 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域ですが1時間足トレンドは下落中であり、明確な反転シグタル確認まで保有を継続します。 |
| 12/10 17:53 | 🟢 BUY | 7,695,426 | 54.91 | 45,664.19 | 0.72 | [gemini-3.5-flash-lite] 1hは下落ですが5分足がRSI14<18.6、ボリンジャー下限割れと強い売られ過ぎの逆張り好機のため打診買い。 |
| 12/10 17:50 | ⚪ HOLD | 7,690,833 | 0.00 | 45,754.81 | 0.50 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で、5分足RSIも極端な売られすぎですが、明確な反転シグナルやローソク足の安定を確認するまで様子見。 |
| 12/10 17:47 | 🔴 SELL | 7,723,227 | 54.97 | 45,754.81 | 0.78 | [gemini-4-hydrogen] 1時間足下降トレンドの中、5分足SMA5<SMA20かつMACDヒストグラム負値で下落継続のため損切り。 |
| 12/10 17:45 | 🟢 BUY | 7,745,258 | 55.19 | 45,931.26 | 0.75 | [gemini-3.5-flash-lite] 1時間足は下降トレンドですが、5分足RSIが26.1と売られ過ぎでボリンジャーバンド下限付近に位置しており、反発狙いの買い。 |
| 12/10 17:44 | ⚪ HOLD | 7,738,882 | 0.00 | 45,995.62 | 0.72 | [再エントリー待機(249s/300s)] [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、5分足でRSI<25、ボリンジャー下限割れと強い売られ過ぎ状態のため小幅リバウンドを狙う。 |
| 12/10 17:41 | ⚪ HOLD | 7,732,950 | 0.00 | 45,995.62 | 0.72 | [再エントリー待機(63s/300s)] [gemini-3.5-flash-lite] 1hは下降ですが5分足でRSI<35かつボリンジャーバンド下限割れの強い売られ過ぎ状態のため逆張り買い |
| 12/10 17:40 | 🔴 SELL | 7,758,486 | 55.26 | 45,995.62 | 0.80 | [gemini-3.5-flash-lite] 1h足がダウントレンドかつ5分足のトレンド悪化、MACDヒストグラムが負で下落圧力が強いため損切り |
| 12/10 17:37 | ⚪ HOLD | 7,768,973 | 0.00 | 46,113.13 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中ですが5分足はボリンジャー下限付近で売られ過ぎのため、様子見を継続します。 |
| 12/10 17:34 | ⚪ HOLD | 7,776,174 | 0.00 | 46,158.80 | 0.70 | [gemini-3.5-flash-lite] 1h足は下降トレンドですが、5分足RSIが32.9と売られ過ぎ圏にあり、含み損中のため様子見とします。 |
| 12/10 17:30 | ⚪ HOLD | 7,772,022 | 0.00 | 46,125.82 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中だが、RSI14が31.9と売られ過ぎ圏にあり、下落一服から現状はホールドして様子見。 |
| 12/10 17:29 | 🟢 BUY | 7,781,484 | 55.49 | 46,178.15 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンドですが、5分足RSIが33.45と売られ過ぎ水準に達し、ボリンジャー下限付近で反発の兆しがあるため打診買い。 |
| 12/10 17:26 | ⚪ HOLD | 7,791,240 | 0.00 | 46,242.91 | 0.80 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、5分足もSMA5<SMA20で慎重姿勢が求められるため見送り。 |
| 12/10 17:23 | 🔴 SELL | 7,778,419 | 55.56 | 46,242.91 | 0.75 | [gemini-3.5-flash] 5分足でSMA5<SMA20かつMACDヒストグラム陰転とトレンド崩壊。上位足も下降傾向のため売却。 |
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
