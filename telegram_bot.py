import requests
from flask import Flask, request

app = Flask(__name__)

API_KEY = "1145918547:AAHb019QCRcL57aPpf8-8MoEDQW3GcyoYZI"

@app.route('/')
def home():
    return "Bot is running!"

@app.route(f'/{API_KEY}', methods=['POST'])
def webhook():
    update = request.get_json()
    if not update or 'message' not in update:
        return "ok"

    message = update['message']
    chat_id = message['chat']['id']
    name = message['from'].get('first_name', '')
    text = message.get('text', '')

    reply = f"أهلًا {name}، كتبت: {text}"
    send_message(chat_id, reply)
    return "ok"

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{API_KEY}/sendMessage"
    requests.post(url, data={"chat_id": chat_id, "text": text})

if __name__ == "__main__":
    app.run(debug=True, port=10000, host="0.0.0.0")
