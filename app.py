from pathlib import Path
import json
import re

from flask import Flask, jsonify, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "faqs.json"

app = Flask(__name__)

# Load sample training examples and response text from the editable JSON file.
with DATASET_PATH.open("r", encoding="utf-8") as file:
    intents = json.load(file)

training_texts = []
training_labels = []
responses = {}

for item in intents:
    tag = item["tag"]
    responses[tag] = item["response"]
    for pattern in item["patterns"]:
        training_texts.append(pattern)
        training_labels.append(tag)

# TF-IDF converts sentences into numerical features; Logistic Regression
# predicts which FAQ category (intent) best matches a student's message.
model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),
    ("classifier", LogisticRegression(max_iter=1000))
])
model.fit(training_texts, training_labels)

FALLBACK = (
    "Sorry, I could not confidently understand that question. "
    "Please try asking about admissions, courses, fees, timings, "
    "scholarships, internships, placements, or contact details."
)

def clean_message(message):
    """Normalize whitespace and remove unwanted control characters."""
    message = re.sub(r"\s+", " ", message).strip()
    return message[:500]

def get_answer(message):
    if not message:
        return "Please type a question so I can help you."

    probabilities = model.predict_proba([message])[0]
    best_index = probabilities.argmax()
    confidence = float(probabilities[best_index])
    intent = model.classes_[best_index]

    # This threshold prevents a weak match from being presented as certain.
    if confidence < 0.22:
        return FALLBACK

    return responses.get(intent, FALLBACK)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = clean_message(str(data.get("message", "")))
    answer = get_answer(message)
    return jsonify({"reply": answer})

@app.get("/health")
def health():
    return jsonify({"status": "ok", "message": "Student chatbot is running."})

if __name__ == "__main__":
    # Replit provides PORT in its environment. The fallback supports local use.
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
