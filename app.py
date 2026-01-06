import os
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from anthropic import Anthropic

# 環境変数の読み込み
load_dotenv()

# Slackアプリの初期化
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

# Anthropic クライアントの初期化
anthropic_client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# システムプロンプトの定義
SYSTEM_PROMPT = "あなたはSlack上の有能なアシスタントです。簡潔かつ丁寧に回答してください。"


@app.event("app_mention")
def handle_app_mention(event, say, ack):
    """
    ボットがメンションされたときのハンドラー

    Args:
        event: Slackイベントオブジェクト
        say: メッセージ送信用の関数
        ack: イベント受信確認用の関数
    """
    # Slackに即座に応答してタイムアウトを防ぐ
    ack()

    try:
        # ユーザーのメッセージからボットのメンションを除去
        user_message = event["text"]
        # メンション部分（<@U...>）を削除
        import re
        user_message = re.sub(r'<@[A-Z0-9]+>', '', user_message).strip()

        # スレッドIDの取得（スレッド内の返信の場合）
        thread_ts = event.get("thread_ts") or event["ts"]

        # Claude APIにメッセージを送信
        response = anthropic_client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=[
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        )

        # Claudeの応答を取得
        claude_response = response.content[0].text
        print(f"claude のレスポンステキスト:{claude_response}")

        # Slackのスレッドに返信
        say(
            text=claude_response,
            thread_ts=thread_ts
        )

    except Exception as e:
        # エラーが発生した場合、Slackにエラーメッセージを送信
        error_message = f"エラーが発生しました: {str(e)}"
        thread_ts = event.get("thread_ts") or event["ts"]
        say(
            text=error_message,
            thread_ts=thread_ts
        )
        # ログにもエラーを出力
        print(f"Error: {e}")


if __name__ == "__main__":
    # Socket Modeでアプリを起動
    handler = SocketModeHandler(app, os.environ.get("SLACK_APP_TOKEN"))
    print("⚡️ Slack Botが起動しました！")
    handler.start()
