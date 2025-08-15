from flask import Flask, request, jsonify, send_from_directory
import pandas as pd
import re

app = Flask(__name__)

# Load responses from CSV
def load_responses():
    df = pd.read_csv("responses.csv")
    intents = []
    for _, row in df.iterrows():
        intents.append({
            "intent": row["intent"],
            "keywords": row["keywords"].split("|"),
            "response": row["response"]
        })
    return intents

intents_data = load_responses()

# Match intent and return reply
def get_response(user_message):
    user_message = user_message.lower()
    for intent in intents_data:
        for keyword in intent["keywords"]:
            if re.search(rf"\b{keyword}\b", user_message):
                return intent["response"]
    return "Sorry, I don't have information on that. Please contact the college office for details."

# Serve the index.html file
@app.route("/")
def index():
    return send_from_directory("", "index.html")

# Chatbot API endpoint
@app.route("/get", methods=["POST"])
def chatbot_reply():
    data = request.get_json()
    user_msg = data.get("msg", "")
    reply = get_response(user_msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
