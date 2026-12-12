# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-12 21:30:49 JST` / 状態更新: `2026-12-12 21:27:15 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,705,464 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 194（監視ログ 14833 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/12 21:27 | ⚪ HOLD | 7,699,066 | 0.00 | 49,928.05 | 0.81 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, Hydrogen:HOLD)] 1時間足は上昇トレンドですが、15分足MACDヒストグラムが負数でモメンタム確認が取れないため見送り。 |
| 12/12 21:22 | ⚪ HOLD | 7,707,051 | 0.00 | 49,928.05 | 0.83 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, Hydrogen:HOLD)] 上位足は上昇トレンドだが15分足MACDヒストグラムが負（-622.15）であり買いエントリー条件を満たさないため静観。 |
| 12/12 21:16 | ⚪ HOLD | 7,707,005 | 0.00 | 49,928.05 | 0.77 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, Hydrogen:HOLD)] 1時間足は上昇トレンドだが、15分足のMACDヒストグラムが負の値となっており短期モメンタムの確認が取れないため見送り。 |
| 12/12 21:12 | ⚪ HOLD | 7,701,511 | 0.00 | 49,928.05 | 0.77 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, Hydrogen:HOLD)] 1時間足は上昇トレンドですが、15分足MACDヒストグラムがマイナスでモメンタムが確認できないため静観します。 |
| 12/12 21:06 | ⚪ HOLD | 7,701,097 | 0.00 | 49,928.05 | 0.80 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, Hydrogen:HOLD)] 1時間足は上昇トレンドですが、15分足MACDヒストグラムが負（-706.48）でありモメンタム条件を満たさないため見送ります。 |
| 12/12 20:31 | ⚪ HOLD | 7,716,287 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] ボリンジャーバンド位置が87%と上限に近く、ルール上の上限82%を超えているため新規買いは見送り様子見。 |
| 12/12 20:15 | ⚪ HOLD | 7,718,982 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1hは上昇トレンドですがボリンジャーバンド位置が95.4%と買われ過ぎ領域のため新規BUYは見送りHOLDします。 |
| 12/12 20:01 | ⚪ HOLD | 7,701,045 | 0.00 | 49,928.05 | 0.80 | [gemini-3.6-flash] 1時間足は上昇トレンドも15分足MACDヒストグラムが負であり、エントリー条件を満たさないため見送り。 |
| 12/12 19:46 | ⚪ HOLD | 7,695,098 | 0.00 | 49,928.05 | 0.75 | [gemini-3.5-flash] 1時間足は上昇トレンドですが、15分足のMACDヒストグラムが負の値となっておりモメンタムが不足しているため見送ります。 |
| 12/12 19:30 | ⚪ HOLD | 7,704,708 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが15mのMACDヒストグラムがマイナスかつBB位置が83.3%と高いため今回は見送り。 |
| 12/12 19:15 | ⚪ HOLD | 7,698,003 | 0.00 | 49,928.05 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが15分足MACDヒストグラムがマイナス圏にあり、条件を満たさないため様子見。 |
| 12/12 19:01 | ⚪ HOLD | 7,698,271 | 0.00 | 49,928.05 | 0.70 | [gemini-3.5-flash-lite] 1hは上昇トレンドですが15分足MACDヒストグラムがマイナスであり条件未達のため見送り |
| 12/12 18:45 | ⚪ HOLD | 7,695,919 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash] 1時間足は上昇トレンドですが、15分足MACDヒストグラムが陰転(-1198)しモメンタム確認条件を満たさないため見送り。 |
| 12/12 18:37 | ⚪ HOLD | 7,694,316 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash] 1時間足は上昇トレンドですが、15分足MACDヒストグラムが負の値となっておりモメンタム条件を満たさないため様子見。 |
| 12/12 18:15 | ⚪ HOLD | 7,706,104 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、15分足のMACDヒストグラムがマイナスかつボリンジャーバンド位置が89.3%と高いため条件を満たさず待機。 |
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
