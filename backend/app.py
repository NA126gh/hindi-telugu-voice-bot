from flask import Flask, request, jsonify
from flask_cors import CORS
import json, datetime

app = Flask(__name__)
CORS(app)

LOG_FILE = "chat_logs.json"

def save_log(user, bot):
    try:
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)
    except:
        logs = []

    logs.append({
        "user": user,
        "bot": bot,
        "time": str(datetime.datetime.now())
    })

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)


def get_reply(text):
    text = text.lower()

    if "namaste" in text:
        return "Namaste! Meeku ela help cheyyanu?"

    if "peru" in text:
        return "Nice to meet you! Nenu meeku help chestanu."

    if "demo" in text:
        return "Sure 👍, meeku demo schedule chestanu."

    return "Okay 👍, ardham chesanu. konchem details ivvandi."


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_msg = data["message"]

    bot_reply = get_reply(user_msg)
    save_log(user_msg, bot_reply)

    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)