# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 10:15:06 JST` / 状態更新: `2026-12-10 10:13:46 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **47,427.41 円** |
| **損益（初期 50,000 円比）** | 📉 **-2,572.59 円（-5.15%）** |
| **最新 BTC/JPY 価格** | 7,992,000 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00593436 BTC |
| **平均取得単価** | 8,018,759 円 |
| **損切り / 利確ライン** | 7,965,000 円 / 8,075,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 39 / 38 / 508（監視ログ 8574 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 10:13 | ⚪ HOLD | 8,000,800 | 0.00 | 47,476.66 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域(30.09)だが、まだ明確な反転シグナルがなく含み損中のためホールド。 |
| 12/10 10:10 | ⚪ HOLD | 8,010,000 | 0.00 | 47,544.40 | 0.60 | [gemini-3.5-flash-lite] BTCは保有中で含み損益が小さく利確・損切条件に未達。5分足は弱いが1時間足上昇トレンド中のためホールド。 |
| 12/10 10:07 | 🟢 BUY | 8,009,137 | 57.10 | 47,519.59 | 0.72 | [gemini-3.5-flash-lite] 1時間足上昇トレンド中、5分足はRSI27.86・ボリンジャー下限付近(9.1%)の売られ過ぎ反転狙いで買い。 |
| 12/10 10:04 | ⚪ HOLD | 8,007,000 | 0.00 | 47,586.17 | 0.75 | [再エントリー待機(122s/300s)] [gemini-3.5-flash-lite] 上位足上昇トレンド中、5分足RSI14が26.9と売られすぎ水準かつBB下限付近に到達したため打診買い。 |
| 12/10 10:02 | 🔴 SELL | 8,003,491 | 57.17 | 47,586.17 | 1.00 | [自動損切り] 売気配(8005092円) <= 損切りライン(8010000円) |
| 12/10 10:01 | ⚪ HOLD | 8,019,329 | 0.00 | 47,737.62 | 0.60 | [gemini-3.5-flash-lite] 含み損が1.09%だが5分足RSIが売られ過ぎ圏(30.68)にあり下落モメンタムの底打ちを待つためHOLD。 |
| 12/10 09:58 | ⚪ HOLD | 8,025,010 | 0.00 | 47,771.38 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準ですが、5分足は下落トレンド継続中でMACDヒストグラムも負のため、様子見を継続します。 |
| 12/10 09:55 | ⚪ HOLD | 8,027,254 | 0.00 | 47,817.30 | 0.60 | [gemini-3.5-flash-lite] RSIが売られすぎ圏ですが、含み損拡大中でトレンドも弱いため現状維持。 |
| 12/10 09:52 | ⚪ HOLD | 8,038,405 | 0.00 | 47,844.64 | 0.60 | [gemini-3.5-flash-lite] 含み損が約-0.86%とロスカット水準の手前であり、ボリンジャー下限付近での推移のため様子見。保持継続。 |
| 12/10 09:48 | ⚪ HOLD | 8,051,586 | 0.00 | 47,927.78 | 0.60 | [gemini-3.5-flash-lite] 含み損(-0.695%)ですが上位足は上昇トレンド中のため、パニック売りを避けポジションを維持します。 |
| 12/10 09:45 | ⚪ HOLD | 8,058,256 | 0.00 | 47,969.34 | 0.65 | [gemini-3.5-flash-lite] 含み損圏内だが5分足SMA5<SMA20かつMACDヒストグラムが負で明確なトレンド崩壊シグナルが出ていないためHOLD |
| 12/10 09:43 | ⚪ HOLD | 8,065,036 | 0.00 | 48,009.71 | 0.65 | [gemini-3.5-flash-lite] 含み損が0.5%を超えたが、上位足は上昇トレンド中であり、5分足ボリンジャーバンド下限付近で反発を様子見する。 |
| 12/10 09:40 | ⚪ HOLD | 8,072,054 | 0.00 | 48,051.48 | 0.70 | [gemini-3.5-flash-lite] 含み損が0.5%未満であり、損切ラインにも達していないため現在のポジションを継続保有します。 |
| 12/10 09:37 | ⚪ HOLD | 8,078,694 | 0.00 | 48,091.01 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足のSMA5<SMA20かつMACD負のため、損切り条件に達するまでは様子見。保持継続。 |
| 12/10 09:34 | ⚪ HOLD | 8,070,060 | 0.00 | 48,031.60 | 0.65 | [gemini-3.5-flash-lite] 保유中ですが含み損が0.5%未満で、5分足は下落モメンタム継続も1時間足は上昇トレンドのため様子見。 |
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
