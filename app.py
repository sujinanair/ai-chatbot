from flask import Flask, render_template, request, jsonify
import json
import random

app = Flask(__name__)

# Load intents
with open('intents.json') as file:
    data = json.load(file)


# 🔥 Advanced response logic (token-based matching)
def get_response(user_input):
    user_words = user_input.lower().split()

    best_match = None
    highest_score = 0

    for intent in data['intents']:
        for pattern in intent['patterns']:
            pattern_words = pattern.lower().split()

            # Count matching words
            score = len(set(user_words) & set(pattern_words))

            if score > highest_score:
                highest_score = score
                best_match = intent

    if highest_score > 0:
        return random.choice(best_match['responses'])

    return "I'm not sure I understand. Can you try saying it differently?"


# Home route
@app.route("/")
def home():
    return render_template("index.html")


# Chatbot response route
@app.route("/get", methods=["POST"])
def chatbot_response():
    user_text = request.form["msg"]
    response = get_response(user_text)
    return jsonify(response)


# Run app
if __name__ == "__main__":
    print("🚀 Advanced AI Chatbot is running...")
    app.run(debug=True)