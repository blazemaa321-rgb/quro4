from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

app = Flask(__name__)
CORS(app)  # allow frontend requests (important!)

# Initialize Gemini client
client = genai.Client(api_key="AIzaSyAe5Ha42H3RHCo-EwPG8hiL41QgX9rsx2A")
chat = client.chats.create(model="gemini-2.0-flash")

@app.route("/chat", methods=["POST"])
def chat_with_gemini():
    data = request.get_json()
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"response": "Please enter a message."})

    # Send user message to Gemini
    res = chat.send_message(user_message)
    print(res)
    return jsonify({"response": res.text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
