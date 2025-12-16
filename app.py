from flask import Flask, request, jsonify
from dotenv import load_dotenv
from flask_cors import CORS
import os
import requests
from openai import OpenAI

app = Flask(__name__)
CORS(app)

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ------------------------
# Predefined FAQ responses
# ------------------------
FAQ_RESPONSES = {
    "return policy": "Our return policy allows returns within 7 days of delivery.",
    "refund": "Refunds are processed within 3-5 business days.",
    "shipping charges": "Shipping is free for orders above ₹499.",
    "payment methods": "We support UPI, Net Banking, Debit/Credit Cards and COD."
}

# ------------------------
# Weather API feature
# ------------------------
def get_weather(city):
    try:
        api_url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(api_url)
        data = response.json()
        temp = data["current_condition"][0]["temp_C"]
        desc = data["current_condition"][0]["weatherDesc"][0]["value"]
        return f"Current temperature in {city} is {temp}°C, {desc}"
    except:
        return "Weather service is not responding right now."

# ------------------------
# Chat Route
# ------------------------
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").lower()

    # 1. FAQ replies
    for keyword in FAQ_RESPONSES:
        if keyword in user_message:
            return jsonify({"reply": FAQ_RESPONSES[keyword]})

    # 2. Weather check
    if "weather" in user_message:
        city = user_message.replace("weather in ", "")
        reply = get_weather(city)
        return jsonify({"reply": reply})

    # 3. AI reply
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a friendly customer support chatbot."},
                {"role": "user", "content": user_message}
            ]
        )
        ai_reply = response.choices[0].message.content
        return jsonify({"reply": ai_reply})

    except Exception as e:
        print("AI error:", e)
        return jsonify({"reply": "Sorry, something went wrong while getting an AI response."})

# ------------------------
# Run Flask server
# ------------------------
if __name__ == "__main__":
    app.run(debug=True)
