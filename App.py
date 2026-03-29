from flask import Flask, request
from twilio.rest import Client
from dotenv import load_dotenv
import os
from handlers import handle_message

# CONFIG
load_dotenv()
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
twilio_whatsapp_number = 'whatsapp:+14155238886'
client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def whatsapp_webhook():
    incoming_msg = request.values.get("Body", "").strip()
    from_number = request.values.get("From", "").strip()
    print(f"Message from {from_number}: {incoming_msg}")

    if not incoming_msg:
        return "Missing message.", 400

    try:
        reply = handle_message(incoming_msg, from_number)
    except Exception as e:
        print(f"Error: {e}")
        reply = "Sorry, something went wrong. Please try again."

    try:
        message = client.messages.create(
            body=reply,
            from_=twilio_whatsapp_number,
            to=from_number
        )
        print("Message sent:", message.sid)
    except Exception as e:
        print(f"Twilio error: {e}")
        return "Error sending reply.", 500

    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
