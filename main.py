import os
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

load_dotenv()

app = App(token=os.getenv("SLACK_BOT_TOKEN"))


@app.message("hello")
def hello(message, say):
    say(f"hello <@{message['user']}")


@app.command("/add")
def add(ack, respond, command):
    ack()
    try:
        a, b = map(float, command["text"].split())
        respond(str(a + b))
    except:
        respond("use: /add 2 3")


@app.event("message")
def handle_message_event(body, say):
    say("what???")


SocketModeHandler(app, os.getenv("SLACK_SOCKET_TOKEN")).start()
