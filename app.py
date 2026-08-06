from flask import Flask, request

app = Flask(__name__)

VERIFY_TOKEN = "EAAPCXfG5R0QBSC5kbca7bwBJQZAd8ZBX6BG1RmgRD4EQdyDaEuCiQKTC865BMBxhaviWOVSBE6rldHhDrp4PifFxDInZBQIap6BVur3VA7lO21KbDCeWDZAsH7qUA4vQBmDZCW1Jjr0sEnpZAqo1EGLq6ugBuF4kHHveZBYMzFBm9iLMwRvcvoChBdTZAfZCVCuobO8VXh7W4ZBgZDZD"

@app.route("/")
def home():
    return "Messenger Bot is running!"

@app.route("/webhook", methods=["GET"])
def verify():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200
    return "Verification failed", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    print(data)
    return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
