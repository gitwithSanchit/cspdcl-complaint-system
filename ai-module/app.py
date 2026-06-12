from flask import Flask, request, jsonify
import joblib
import os

app = Flask(__name__)

# Load trained ML models
CATEGORY_MODEL_PATH = "category_model.pkl"
PRIORITY_MODEL_PATH = "priority_model.pkl"

category_model = None
priority_model = None

if os.path.exists(CATEGORY_MODEL_PATH) and os.path.exists(PRIORITY_MODEL_PATH):
    category_model = joblib.load(CATEGORY_MODEL_PATH)
    priority_model = joblib.load(PRIORITY_MODEL_PATH)
    print("✅ ML models loaded successfully")
else:
    print("⚠️  ML models not found, run train_model.py first. Falling back to keyword matching.")


# ---- FALLBACK KEYWORD LOGIC (used only if ML models are missing) ----
CATEGORY_KEYWORDS = {
    "POWER_OUTAGE": ["no electricity", "no power", "power cut", "outage", "blackout", "light gone", "bijli nahi", "current nahi"],
    "HIGH_BILL": ["high bill", "excess bill", "wrong bill", "overbill", "overcharged", "billing issue"],
    "METER_ISSUE": ["meter", "faulty meter", "meter not working", "meter reading"],
    "NEW_CONNECTION": ["new connection", "new electricity", "apply connection", "new meter"]
}

HIGH_PRIORITY_KEYWORDS = ["hospital", "urgent", "emergency", "fire", "transformer", "spark", "burning", "shock"]
MEDIUM_PRIORITY_KEYWORDS = ["since morning", "since yesterday", "whole day", "frequent"]


def keyword_categorize(text):
    text = text.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return category
    return "OTHER"


def keyword_priority(text):
    text = text.lower()
    for keyword in HIGH_PRIORITY_KEYWORDS:
        if keyword in text:
            return "HIGH"
    for keyword in MEDIUM_PRIORITY_KEYWORDS:
        if keyword in text:
            return "MEDIUM"
    return "LOW"


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    if not data or "description" not in data:
        return jsonify({"error": "description is required"}), 400

    description = data["description"]

    if category_model and priority_model:
        category = category_model.predict([description])[0]
        priority = priority_model.predict([description])[0]
        method = "ml_model"
    else:
        category = keyword_categorize(description)
        priority = keyword_priority(description)
        method = "keyword_fallback"

    return jsonify({
        "category": category,
        "priority": priority,
        "method": method,
        "description_received": description
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "AI module is running",
        "models_loaded": category_model is not None
    })


if __name__ == "__main__":
    app.run(port=5000, debug=True)