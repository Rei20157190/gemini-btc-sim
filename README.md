# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 04:29:45 JST` / 状態更新: `2026-12-10 04:29:44 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,088.95 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,911.05 円（-3.82%）** |
| **最新 BTC/JPY 価格** | 7,999,392 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00601160 BTC |
| **平均取得単価** | 8,012,453 円 |
| **損切り / 利確ライン** | 7,926,000 円 / 8,130,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 30 / 29 / 389（監視ログ 6635 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 04:29 | 🟢 BUY | 8,002,838 | 57.80 | 48,088.95 | 0.72 | [gemini-3.5-flash-lite] 1時間足は上昇トレンド中であり、5分足はRSI(14)<25かつボリンジャーバンド下限付近の過売り状態から反発を狙うため買い |
| 12/10 04:27 | ⚪ HOLD | 8,021,825 | 0.00 | 48,167.64 | 0.82 | [再エントリー待機(228s/300s)] [gemini-3.5-flash] 1時間足は上昇トレンド維持。5分足RSI 27.44、BB位置2.4%と過度な売られすぎ領域からの下げ止まりを捉えた押し目買い。 |
| 12/10 04:24 | ⚪ HOLD | 8,000,000 | 0.00 | 48,167.64 | 0.75 | [再エントリー待機(32s/300s)] [gemini-3.5-flash-lite] 1時間足は上昇トレンド中であり、5分足はRSI14が24.34と売られ過ぎ圏かつボリンジャーバンド下限を下回る極端な下落から逆張りでの買い場と判断。 |
| 12/10 04:24 | ⚪ HOLD | 7,980,023 | 0.00 | 48,167.64 | 0.75 | [再エントリー待機(15s/300s)] [gemini-3.5-flash-lite] 1時間足は上昇トレンド中で、5分足はRSI(14)<25かつボリンジャーバンド下限割れ（position_pct < 0）と強烈な売られ過ぎシグナルが出ているため逆張り買いを狙う。 |
| 12/10 04:24 | 🔴 SELL | 8,004,660 | 57.87 | 48,167.64 | 0.85 | [gemini-3.5-flash] 5分足トレンドが崩壊（SMA5<SMA20かつMACDヒストグラム負）。Fed利上げ報道による急落を受け損切り判定。 |
| 12/10 04:22 | ⚪ HOLD | 8,040,391 | 0.00 | 48,441.60 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域ですが直近の急落トレンドが継続中であり、ポジション保持で様子見します。 |
| 12/10 04:18 | 🟢 BUY | 8,039,930 | 58.20 | 48,407.22 | 0.75 | [gemini-3.5-flash-lite] 1時間足は上昇トレンド中。5分足はRSI<35の売られ過ぎ（下限突破）から安定化の兆しがあり押し目買いを狙う。 |
| 12/10 04:15 | ⚪ HOLD | 8,043,654 | 0.00 | 48,496.19 | 0.75 | [再エントリー待機(180s/300s)] [gemini-3.5-flash-lite] 1時間足上昇トレンド中、5分足はボリンジャー下限割れからRSI31.35と売られ過ぎ。押し目買いを狙う。 |
| 12/10 04:13 | ⚪ HOLD | 8,048,384 | 0.00 | 48,496.19 | 0.72 | [再エントリー待機(61s/300s)] [gemini-3.5-flash-lite] 1時間足はUPTRENDで、5分足はRSI14<28、ボリンジャー下限を下抜ける強い売られすぎ状態。反発狙いで買い。 |
| 12/10 04:12 | 🔴 SELL | 8,023,806 | 58.27 | 48,496.19 | 0.78 | [gemini-4-hydrogen] 5分足でSMA5<SMA20・MACDヒストグラム陰転の下降転換となり、直近SL(802.1万円)割れ・含み損-0.92%のため損切り。 |
| 12/10 04:09 | ⚪ HOLD | 8,057,003 | 0.00 | 48,757.92 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足で急落中。含み損が0.5%未満かつ利確・損切条件を満たさないためHOLD。 |
| 12/10 04:09 | 🟢 BUY | 8,085,262 | 58.78 | 48,883.79 | 0.75 | [gemini-3.5-flash-lite] 上位足上昇トレンド中、5分足はボリンジャー下限割れで強烈な売られすぎ(RSI31.99, pos-25%)となり逆張り買い場 |
| 12/10 04:08 | ⚪ HOLD | 8,062,934 | 0.00 | 48,985.12 | 0.75 | [再エントリー待機(276s/300s)] [gemini-3.5-flash-lite] 1時間足上昇トレンド中であり、5分足RSIが29.5と売られ過ぎでボリンジャーバンド下限を大きく下回る反転妙味の局面。 |
| 12/10 04:08 | ⚪ HOLD | 8,040,000 | 0.00 | 48,985.12 | 0.80 | [再エントリー待機(262s/300s)] [gemini-3.5-flash-lite] 1h足UPTREND中の5分足急落でRSI14が27.34と強く売られすぎ、絶好の押し目買いチャンス。 |
| 12/10 04:08 | ⚪ HOLD | 8,013,760 | 0.00 | 48,985.12 | 0.82 | [再エントリー待機(240s/300s)] [gemini-3.5-flash-lite] 1時間足上昇トレンド中、5分足RSIが25.35と売られ過ぎでボリンジャー下限を下回り、反発期待の押し目買い局面。 |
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
