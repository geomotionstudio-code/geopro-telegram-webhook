from flask import Flask, request
import requests
import os

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    requests.post(url, json=payload)

@app.route("/", methods=["POST"])
def webhook():
    data = request.json

    signal = data.get("signal", "UNKNOWN")
    symbol = data.get("symbol", "???")
    tf = data.get("timeframe", "15m")

    if signal == "PRE-NOW LONG":
        msg = f"🟦 *PRE-NOW LONG*\n📊 {symbol}\n⏱ {tf}\n👉 Prepara entrada"
    elif signal == "PRE-NOW SHORT":
        msg = f"🟦 *PRE-NOW SHORT*\n📊 {symbol}\n⏱ {tf}\n👉 Prepara entrada"
    elif signal == "NOW LONG":
        msg = f"🟢 *NOW LONG*\n📊 {symbol}\n⏱ {tf}\n🚀 ENTRADA"
    elif signal == "NOW SHORT":
        msg = f"🔴 *NOW SHORT*\n📊 {symbol}\n⏱ {tf}\n🚀 ENTRADA"
    else:
        msg = f"⚠️ Senyal desconegut\n{data}"

    send_telegram(msg)
    return {"status": "ok"}
