from flask import Flask, render_template, request, jsonify
import joblib
import traceback

app = Flask(__name__)

# 🔹 Home Page
@app.route("/")
def home():
    return render_template("home.html")

# 🔹 Predictor Page (GET)
@app.route("/predict", methods=["GET"])
def predict_page():
    return render_template("predict.html")

# 🔹 Predictor Logic (POST)
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    print("Received data:", data)

    try:
        # Load model components
        encoders = joblib.load("App/model/encoders.pkl")
        scaler = joblib.load("App/model/scaler.pkl")
        model = joblib.load("App/model/learner_profile_model.pkl")

        # Extract inputs
        subject = data.get("Subject", "")
        learning_style = data.get("LearningStyle", "")
        study_hours = float(data.get("StudyHours", 0))
        motivation = float(data.get("Motivation", 0))
        difficulty = float(data.get("Difficulty", 0))
        past_score = float(data.get("PastScore", 0))
        test_anxiety = float(data.get("TestAnxiety", 0))
        sleep_hours = float(data.get("SleepHours", 0))

        # Encode categorical
        subject_encoded = encoders["Subject"].transform([subject])[0]
        style_encoded = encoders["LearningStyle"].transform([learning_style])[0]

        # Scale numeric
        scaled_numeric = scaler.transform([[study_hours, motivation, difficulty, past_score]])[0]

        # Final input vector
        full_input = [
            subject_encoded,
            scaled_numeric[0],
            scaled_numeric[1],
            scaled_numeric[2],
            scaled_numeric[3],
            test_anxiety,
            sleep_hours,
            style_encoded
        ]
        print("Final input vector:", full_input)

        # Predict
        prediction = model.predict([full_input])[0]
        learning_level = str(prediction)

        # Confidence score
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba([full_input])
            class_index = list(model.classes_).index(learning_level)
            confidence_score = round(float(proba[0][class_index]) * 100, 2)
        else:
            confidence_score = "N/A"

        # Optional feedback
        feedback = {
            "Beginner": "🐣 Just getting started",
            "Intermediate": "🚀 Making progress",
            "Advanced": "🧠 High performer",
            "Expert": "🏆 Top of the class"
        }.get(learning_level, "🔍 Unknown level")

        return jsonify({
            "LearningLevel": learning_level,
            "ConfidenceScore": confidence_score,
            "Feedback": feedback
        })

    except Exception as e:
        print("❌ Prediction error:")
        traceback.print_exc()
        return jsonify({"error": "Prediction failed."})

# 🔹 Tracker Page
@app.route("/tracker")
def tracker():
    return render_template("tracker.html")

import json

@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():
    if request.method == "POST":
        try:
            # Safely extract user input
            data = request.get_json()
            user_input = str(data.get("message", "")).lower().strip()
            print("User message:", user_input)

            # Load knowledge base
            kb_path = "App/chatbot/kb.json"
            with open(kb_path, "r", encoding="utf-8") as f:
                kb = json.load(f)

            # Validate kb structure
            if not isinstance(kb, dict):
                raise ValueError("kb.json is not a valid dictionary")

            # Search for matching key
            reply = None
            for key in kb:
                if key.lower() in user_input:
                    reply = kb[key]
                    break

            if not reply:
                reply = "Sorry, I don't have an answer for that."

            return jsonify({"reply": reply})

        except Exception as e:
            print("❌ Chatbot error:")
            traceback.print_exc()
            return jsonify({"reply": "⚠️ Genie is offline due to an internal error."})

    return render_template("chatbot.html")
# 🔹 Dashboard Page
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# 🔹 Materials Page
@app.route("/materials")
def materials():
    return render_template("materials.html")

# 🔹 Videos Page
@app.route("/videos")
def videos():
    return render_template("videos.html")

# 🔹 Tests Page
@app.route("/tests")
def tests():
    return render_template("tests.html")

# 🔹 Run App
if __name__ == "__main__":
    app.run(debug=True)