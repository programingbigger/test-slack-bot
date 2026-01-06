# Slack + Claude チャットボット

Slack Bolt (Socket Mode) と Anthropic Claude API を使用したチャットボットです。

## 技術スタック

- **言語**: Python 3.x
- **Slack SDK**: slack-bolt (Socket Mode)
- **AI モデル**: Anthropic Claude 3.5 Sonnet
- **環境変数管理**: python-dotenv

## 機能

- Slack上でボットにメンション(`@bot名`)すると、Claudeが応答します
- スレッド内での返信に対応
- エラーハンドリング機能付き

---

## セットアップ手順

### 1. 仮想環境の作成とアクティベート

```bash
# 仮想環境を作成
python3 -m venv venv

# 仮想環境をアクティベート（macOS/Linux）
source venv/bin/activate

# 仮想環境をアクティベート（Windows）
venv\Scripts\activate
```

### 2. 必要なライブラリのインストール

```bash
pip install -r requirements.txt
```

### 3. 環境変数の設定

`.env.example`を`.env`にコピーして、必要な値を設定します。

```bash
cp .env.example .env
```

`.env`ファイルを編集して、以下の値を設定してください：

```
SLACK_BOT_TOKEN=xoxb-あなたのボットトークン
SLACK_APP_TOKEN=xapp-あなたのアプリトークン
ANTHROPIC_API_KEY=sk-ant-あなたのAPIキー
```

---

## Slackアプリの設定

### 1. Slackアプリの作成

1. [Slack API](https://api.slack.com/apps)にアクセス
2. 「Create New App」をクリック
3. 「From scratch」を選択
4. アプリ名とワークスペースを選択して作成

### 2. Socket Modeの有効化

1. 左サイドバーの「Socket Mode」をクリック
2. 「Enable Socket Mode」をONにする
3. App-Level Tokenを生成（`connections:write`スコープが必要）
4. 生成されたトークン（`xapp-...`）を`.env`の`SLACK_APP_TOKEN`に設定

### 3. Bot Token Scopesの設定

1. 左サイドバーの「OAuth & Permissions」をクリック
2. 「Scopes」→「Bot Token Scopes」セクションで以下を追加：
   - `app_mentions:read` - ボットへのメンションを読み取る
   - `chat:write` - メッセージを送信する

### 4. Event Subscriptionsの設定

1. 左サイドバーの「Event Subscriptions」をクリック
2. 「Enable Events」をONにする
3. 「Subscribe to bot events」で以下を追加：
   - `app_mention` - ボットがメンションされたとき

### 5. ボットのインストール

1. 左サイドバーの「Install App」をクリック
2. 「Install to Workspace」をクリック
3. 権限を確認して「許可する」をクリック
4. 生成された「Bot User OAuth Token」（`xoxb-...`）を`.env`の`SLACK_BOT_TOKEN`に設定

### 6. Anthropic API Keyの取得

1. [Anthropic Console](https://console.anthropic.com/)にアクセス
2. API Keyを生成
3. 生成されたキー（`sk-ant-...`）を`.env`の`ANTHROPIC_API_KEY`に設定

---

## 起動手順

### アプリの起動

```bash
python app.py
```

正常に起動すると、以下のメッセージが表示されます：

```
⚡️ Slack Botが起動しました！
```

### ボットの使用方法

1. Slackワークスペースで、ボットを任意のチャンネルに招待します
2. チャンネル内でボットにメンション（`@bot名 メッセージ`）を送信
3. ボットがスレッドで返信します

例：
```
@MyBot こんにちは！
```

---

## ファイル構成

```
.
├── app.py              # メインアプリケーション
├── requirements.txt    # 依存ライブラリ
├── .env               # 環境変数（作成が必要）
├── .env.example       # 環境変数のサンプル
└── README.md          # このファイル
```

---

## トラブルシューティング

### ボットが反応しない場合

1. `.env`ファイルの設定値が正しいか確認
2. Slackアプリの設定で`app_mention`イベントが有効になっているか確認
3. ボットがチャンネルに招待されているか確認
4. コンソールにエラーが出ていないか確認

### タイムアウトエラーが発生する場合

- Socket Modeが有効になっているか確認
- `SLACK_APP_TOKEN`が正しく設定されているか確認

### Claude APIエラーが発生する場合

- `ANTHROPIC_API_KEY`が正しく設定されているか確認
- APIの利用上限に達していないか確認

---

## ライセンス

このプロジェクトはサンプルコードです。自由に改変・利用してください。
