# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 03:59:45 JST` / 状態更新: `2026-12-10 03:57:42 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,467.16 円** |
| **損益（初期 50,000 円比）** | 📉 **-532.84 円（-1.07%）** |
| **最新 BTC/JPY 価格** | 8,202,280 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00602634 BTC |
| **平均取得単価** | 8,206,218 円 |
| **損切り / 利確ライン** | 8,148,000 円 / 8,275,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 27 / 26 / 373（監視ログ 6480 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 03:57 | ⚪ HOLD | 8,202,641 | 0.00 | 49,429.52 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが、MACDヒストグラムがマイナスかつ利益率や利確条件に達していないためホールドします。 |
| 12/10 03:56 | ⚪ HOLD | 8,225,000 | 0.00 | 49,527.67 | 0.70 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限に達していますが、含み益が0.5%未満でトレンドも維持されているためHOLD |
| 12/10 03:53 | ⚪ HOLD | 8,214,505 | 0.00 | 49,498.86 | 0.80 | [gemini-3.5-flash] 1時間足上昇トレンド継続中。未実現損益0.10%と利確目標0.5%未達であり、SMA5>SMA20のためトレンド崩壊の損切り条件にも該当せずHOLD判定。 |
| 12/10 03:52 | ⚪ HOLD | 8,190,000 | 0.00 | 49,393.25 | 0.60 | [gemini-3.5-flash-lite] 1h足は上昇トレンドだが5分足のMACDヒストグラムがマイナスで勢いが弱いため、現状はポジションを保持して様子見。 |
| 12/10 03:48 | ⚪ HOLD | 8,189,723 | 0.00 | 49,354.06 | 0.70 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足のMACDがマイナス圏で推移し損益率も微小な含み損のため、様子見を継続する。 |
| 12/10 03:45 | ⚪ HOLD | 8,182,000 | 0.00 | 49,302.31 | 0.60 | [gemini-3.5-flash-lite] 含み損小幅でトレンド混在のためホールドを継続。5分足MACDヒストグラムがマイナス圏。 |
| 12/10 03:43 | ⚪ HOLD | 8,187,282 | 0.00 | 49,335.31 | 0.65 | [gemini-3.5-flash-lite] 含み損小幅だが、5分足のモメンタム低下とMACDヒストグラムのマイナス推移のため、現在はHOLDを維持。 |
| 12/10 03:40 | ⚪ HOLD | 8,182,816 | 0.00 | 49,328.77 | 0.60 | [gemini-3.5-flash-lite] 含み損が小さく、1時間足は上昇トレンドのため、様子見してホールドを継続。 |
| 12/10 03:37 | ⚪ HOLD | 8,200,001 | 0.00 | 49,415.99 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですがMACDヒストグラムがマイナスへ転じており、含み損小幅のためホールドして様子見します。 |
| 12/10 03:34 | ⚪ HOLD | 8,202,325 | 0.00 | 49,430.00 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、5分足のMACDヒストグラムが負であり、含み損も小幅なため様子見。 |
| 12/10 03:31 | ⚪ HOLD | 8,197,980 | 0.00 | 49,408.46 | 0.70 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが、含み損が浅く、5分足のMACDヒストグラムがマイナスでモメンタムが弱いためHOLDします。 |
| 12/10 03:28 | ⚪ HOLD | 8,182,857 | 0.00 | 49,312.67 | 0.60 | [gemini-3.5-flash-lite] 含み損が約0.28%でロスカット条件および利益確定条件のいずれも満たしていないため、ポジションを維持します。 |
| 12/10 03:25 | ⚪ HOLD | 8,183,029 | 0.00 | 49,312.67 | 0.60 | [gemini-3.5-flash-lite] 含み損が浅く、5分足はSMA5とSMA20が接近しMACDヒストグラムが負で勢いが弱いため様子見します。 |
| 12/10 03:22 | ⚪ HOLD | 8,193,604 | 0.00 | 49,377.44 | 0.60 | [gemini-3.5-flash-lite] 1h足は上昇トレンドですが、5分足MACDヒストグラムがマイナスで勢いがやや弱まっているため、ポジションを維持して様子見します。 |
| 12/10 03:19 | ⚪ HOLD | 8,193,603 | 0.00 | 49,388.91 | 0.75 | [gemini-3.5-flash] 1時間足は強い上昇トレンドを維持。5分足SMA5>SMA20を保っており、ストップロス未到達のため静観しHOLD継続。 |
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
