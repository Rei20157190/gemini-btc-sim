# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-10 05:59:47 JST` / 状態更新: `2026-12-10 05:57:22 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,680.33 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,319.67 円（-2.64%）** |
| **最新 BTC/JPY 価格** | 8,079,740 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00602425 BTC |
| **平均取得単価** | 8,049,963 円 |
| **損切り / 利確ライン** | 7,950,000 円 / 8,180,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 34 / 33 / 427（監視ログ 7140 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/10 05:57 | ⚪ HOLD | 8,063,364 | 0.00 | 48,564.35 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、ボリンジャーバンド上限付近で利確条件に満たず様子見する。 |
| 12/10 05:54 | ⚪ HOLD | 8,064,064 | 0.00 | 48,570.02 | 0.65 | [gemini-3.5-flash-lite] 1hは上昇トレンド継続中ですが、BB上限付近(87.9%)で利食い基準(0.5%)に未達のため保有を継続します。 |
| 12/10 05:50 | ⚪ HOLD | 8,047,529 | 0.00 | 48,470.37 | 0.65 | [gemini-3.5-flash-lite] 含み損益率が条件未達かつトレンドやモメンタムに明確な破綻がないためポジションを維持します。 |
| 12/10 05:47 | 🟢 BUY | 8,040,303 | 58.19 | 48,427.10 | 0.70 | [gemini-3.5-flash-lite] 1時間足はUPTRENDで、5分足もSMA5>SMA20かつMACDヒストグラムがプラス圏で推移しているため、押し目買いを狙います。 |
| 12/10 05:46 | ⚪ HOLD | 8,067,072 | 0.00 | 48,494.98 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですがボリンジャーバンド位置が91.7%と高く、出来高が極端に低いためBUYを見送りHOLDとします。 |
| 12/10 05:44 | ⚪ HOLD | 8,059,797 | 0.00 | 48,494.98 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足のボリンジャーバンド位置が85.4%と高くボリュームも少ないため様子見。 |
| 12/10 05:42 | ⚪ HOLD | 8,039,495 | 0.00 | 48,494.98 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが5分足の出来高が非常に低く（0.21）、確実なエントリーシグナルを待つためHOLDします。 |
| 12/10 05:39 | 🔴 SELL | 8,023,128 | 58.26 | 48,494.98 | 0.75 | [gemini-3.5-flash-lite] 含み益が0.63%に達し、1時間足トレンドやMACDヒストグラムの勢い低下が見られるため利益確定します。 |
| 12/10 05:37 | ⚪ HOLD | 8,002,314 | 0.00 | 48,445.84 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.5%未満で、モメンタムと出来高が弱いためHOLDを継続。 |
| 12/10 05:34 | ⚪ HOLD | 8,011,774 | 0.00 | 48,471.21 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.49%で目標の0.5%にほぼ達しているが、モメンタムやRSIに強い過熱感がないため現状維持。 |
| 12/10 05:31 | ⚪ HOLD | 8,025,199 | 0.00 | 48,561.91 | 0.60 | [gemini-3.5-flash-lite] 含み益が0.66%に達したが、上位足は上昇トレンド中でMACDヒストグラムもプラスのため継続保有し様子見。 |
| 12/10 05:28 | ⚪ HOLD | 7,998,074 | 0.00 | 48,392.14 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが5分足はSMA5<SMA20で調整中。含み益は0.5%未満で利確条件に達せず保有継続。 |
| 12/10 05:25 | ⚪ HOLD | 8,010,358 | 0.00 | 48,456.07 | 0.65 | [gemini-3.5-flash-lite] 含み益が0.477%で条件の0.5%に未達かつ、上位足は上昇トレンドのためホールドを維持します。 |
| 12/10 05:23 | ⚪ HOLD | 7,987,084 | 0.00 | 48,316.38 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、5分足はSMA5<SMA20かつMACDヒストグラムが負でモメンタムが低下しているため、利益確定条件の未達を確認しつつHOLDとします。 |
| 12/10 05:21 | 🟢 BUY | 7,962,744 | 57.89 | 48,161.45 | 0.65 | [gemini-3.5-flash-lite] 1h上昇トレンド継続中。5分足RSI低下及びボリンジャー下限近辺での反発狙いの押し目買い。 |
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
