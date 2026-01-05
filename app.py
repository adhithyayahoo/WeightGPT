import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

# ---------------- LOAD ENV ----------------
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-2.5-flash"

if not GEMINI_API_KEY:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file")

# ---------------- GEMINI MODEL ----------------
def get_gemini_llm():
    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        google_api_key=GEMINI_API_KEY,
        temperature=0.7
    )

model = get_gemini_llm()

# ---------------- FLASK APP ----------------
app = Flask(__name__, template_folder="templates")
CORS(app)

# ---------------- MEMORY ----------------
chat_history = []   # stores last messages


# ---------------- ROUTES ----------------
@app.route("/")
def index():
    return render_template("chat.html")


@app.route("/health")
def health():
    return jsonify({"message": "WeightGPT Gemini Backend Running"})


# ---------------- CHAT ENDPOINT ----------------
@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "Message required"}), 400

    chat_history.append(f"User: {user_message}")
    chat_history[:] = chat_history[-10:]

    conversation = "\n".join(chat_history)

    prompt = f"""
You are WeightGPT, an English-speaking AI fitness assistant.
Always respond in English.

Conversation so far:
{conversation}

Reply clearly and helpfully.
"""

    response = model.invoke(prompt)
    ai_reply = response.content

    chat_history.append(f"AI: {ai_reply}")

    return jsonify({"ai_response": ai_reply})


   
# ---------------- GET SUGGESTIONS ----------------
@app.route("/suggestions", methods=["POST"])
def suggestions():
    global chat_history

    data = request.json

    age = data.get("age")
    weight = data.get("weight")
    height = data.get("height")
    gender = data.get("gender")
    goal = data.get("goal")
    activity = data.get("activity")

    prompt = f"""
You are WeightGPT, an expert fitness coach.

User details:
- Age: {age}
- Weight: {weight} kg
- Height: {height} cm
- Gender: {gender}
- Goal: {goal}
- Activity Level: {activity}

Give:
1. BMI result
2. Diet advice
3. Workout plan
4. Daily tips

Respond clearly in bullet points.
"""

    response = model.invoke(prompt)
    ai_reply = response.content

    # Store in memory
    chat_history.append("User submitted fitness details")
    chat_history.append(f"AI: {ai_reply}")
    chat_history = chat_history[-10:]

    return jsonify({"suggestions": ai_reply})


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
