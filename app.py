from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
from datetime import datetime
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)  # ← add this line

# --- LOAD MODEL AND ENCODERS ---
model = joblib.load("mindcheck_model.pkl")
sleep_enc = joblib.load("sleep_enc.pkl")


client = MongoClient(
    "mongodb+srv://sweetup2018_db_user:Facejimin%40123@cluster0.ltzxdw8.mongodb.net/?appName=Cluster0"
)
db = client.mindcheck
collection = db.responses



def calculate_wellness(data):
    try:
        sleep = sleep_enc.transform([data.get("Sleep_Quality")])[0]
    except ValueError as e:
        return {"error": f"Invalid input value: {str(e)}"}

    # These come in as numbers directly from the form (0–5)
    stress = int(data.get("Stress_Level", 0))
    financial = int(data.get("Financial_Stress", 0))
    anxiety = int(data.get("Anxiety_Score", 0))
    depression = int(data.get("Depression_Score", 0))

    features = np.array([[stress, financial, sleep, anxiety, depression]])

    prediction = model.predict(features)[0]
    confidence = round(max(model.predict_proba(features)[0]) * 100)

    messages = {
        "Low": "Your responses suggest low stress. Keep maintaining healthy habits.",
        "Moderate": "You may be experiencing moderate stress. Regular self-care could help.",
        "High": "You may be experiencing high stress. Seeking support may be beneficial."
    }

    return {
        "level": prediction,
        "confidence": f"{confidence}%",
        "message": messages.get(prediction, "Thank you for checking in.")
    }



@app.route("/")
def home():
    return "MindCheck Backend is Running"


@app.route("/responses", methods=["GET"])
def get_responses():
    data = list(collection.find({}, {"_id": 0}))
    return jsonify(data)


@app.route("/submit", methods=["POST"])
def submit_response():
    data = request.json

    result = calculate_wellness(data)

    if "error" in result:
        return jsonify(result), 400

    # data["timestamp"] = datetime.now()
    # data["source"] = "user"
    # data["result"] = result
    # collection.insert_one(data)   # comment this out temporarily

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
