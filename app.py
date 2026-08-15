"""
Flask backend for the AI Chatbot for Student Support Service.

Endpoints:
    GET  /            -> chat UI
    POST /chat         -> {"message": "..."} -> {"reply": "...", "tag": "...", "confidence": 0.0}
    GET  /history       -> returns this session's chat log (demo/report purposes)
"""
from flask import Flask, render_template, request, jsonify, session
from chatbot.model import StudentSupportChatbot
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")

bot = StudentSupportChatbot()

# In-memory log of all conversations (for demo / report screenshots).
# For a production deployment this would be a database table instead.
conversation_log = []


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    reply, tag, confidence = bot.get_response(user_message)

    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user": user_message,
        "bot": reply,
        "intent": tag,
        "confidence": round(confidence, 3),
    }
    conversation_log.append(entry)

    return jsonify({"reply": reply, "tag": tag, "confidence": round(confidence, 3)})


@app.route("/history")
def history():
    return jsonify(conversation_log)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
