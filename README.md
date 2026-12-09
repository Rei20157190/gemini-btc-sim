# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 04:44:52 JST` / 状態更新: `2026-12-10 04:43:37 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **47,797.43 円** |
| **損益（初期 50,000 円比）** | 📉 **-2,202.57 円（-4.41%）** |
| **最新 BTC/JPY 価格** | 8,028,699 円 |
| **現金残高（JPY）** | 47,797.43 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 30 / 30 / 399（監視ログ 6719 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 04:43 | ⚪ HOLD | 8,041,764 | 0.00 | 47,797.43 | 0.78 | [gemini-4-hydrogen] FRB利上げとタカ派見通しの悪材料に加え、5分足はSMA5<SMA20・MACD負・出来高減のため反転確認待ちで様子見。 |
| 12/10 04:41 | ⚪ HOLD | 8,015,459 | 0.00 | 47,797.43 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足の出来高が低調でMACDヒストグラムも負であり、様子見が適切。 |
| 12/10 04:39 | ⚪ HOLD | 8,048,210 | 0.00 | 47,797.43 | 0.72 | [再エントリー待機(231s/300s)] [gemini-3.5-flash-lite] 1時間足は上昇トレンド中でRSIは低め、下位足ではボリンジャー下限付近から反発の兆しがあり買い好機。 |
| 12/10 04:39 | ⚪ HOLD | 8,069,083 | 0.00 | 47,797.43 | 0.72 | [再エントリー待機(204s/300s)] [gemini-3.5-flash-lite] 1時間足はUPTRENDで直近下落から反発の兆し。RSI41、ボリンジャー下位からの反発狙い。 |
| 12/10 04:38 | ⚪ HOLD | 8,035,208 | 0.00 | 47,797.43 | 0.75 | [再エントリー待機(153s/300s)] [gemini-3.5-flash-lite] 1h上位足上昇トレンド中、5分足はボリンジャー下限付近でRSI34と売られ過ぎ。押し目買いの好機。 |
| 12/10 04:38 | ⚪ HOLD | 8,008,207 | 0.00 | 47,797.43 | 0.75 | [再エントリー待機(134s/300s)] [gemini-3.5-flash-lite] 1時間足上昇トレンド中、5分足はRSI<35・BB下限近辺の売られ過ぎ状態で絶好の押し目買いチャンス。 |
| 12/10 04:37 | ⚪ HOLD | 7,987,144 | 0.00 | 47,797.43 | 0.70 | [再エントリー待機(91s/300s)] [gemini-3.5-flash] 1時間足は上昇トレンドを維持。5分足RSI(26.16)やBB位置(6.3%)が売られすぎを示しており押し目買い好機。 |
| 12/10 04:36 | 🔴 SELL | 7,960,419 | 57.43 | 47,797.43 | 0.85 | [gemini-3.5-flash] 5分足SMA5<SMA20かつMACDヒストグラム負で短期トレンドが崩壊しており、損切りルールに従い売却。 |
| 12/10 04:35 | ⚪ HOLD | 7,987,556 | 0.00 | 48,012.12 | 0.68 | [gemini-4-hydrogen] 1時間足は上昇トレンド維持。5分足はRSI27・BB下限付近で売られ過ぎかつ出来高減。損切りライン(792.6万円)未到達のため反発待ちでHOLD。 |
| 12/10 04:34 | ⚪ HOLD | 8,016,016 | 0.00 | 48,168.62 | 0.70 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが5分足は下落・揉み合い中。利益率は低くモメンタムが弱いためHOLDして様子見します。 |
| 12/10 04:30 | ⚪ HOLD | 8,004,160 | 0.00 | 48,098.63 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ圏ですがSMA5<SMA20かつMACDヒストグラムが負のため様子見します |
| 12/10 04:29 | 🟢 BUY | 8,002,838 | 57.80 | 48,088.95 | 0.72 | [gemini-3.5-flash-lite] 1時間足は上昇トレンド中であり、5分足はRSI(14)<25かつボリンジャーバンド下限付近の過売り状態から反発を狙うため買い |
| 12/10 04:27 | ⚪ HOLD | 8,021,825 | 0.00 | 48,167.64 | 0.82 | [再エントリー待機(228s/300s)] [gemini-3.5-flash] 1時間足は上昇トレンド維持。5分足RSI 27.44、BB位置2.4%と過度な売られすぎ領域からの下げ止まりを捉えた押し目買い。 |
| 12/10 04:24 | ⚪ HOLD | 8,000,000 | 0.00 | 48,167.64 | 0.75 | [再エントリー待機(32s/300s)] [gemini-3.5-flash-lite] 1時間足は上昇トレンド中であり、5分足はRSI14が24.34と売られ過ぎ圏かつボリンジャーバンド下限を下回る極端な下落から逆張りでの買い場と判断。 |
| 12/10 04:24 | ⚪ HOLD | 7,980,023 | 0.00 | 48,167.64 | 0.75 | [再エントリー待機(15s/300s)] [gemini-3.5-flash-lite] 1時間足は上昇トレンド中で、5分足はRSI(14)<25かつボリンジャーバンド下限割れ（position_pct < 0）と強烈な売られ過ぎシグナルが出ているため逆張り買いを狙う。 |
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
