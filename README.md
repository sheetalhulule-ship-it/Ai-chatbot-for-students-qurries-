# Ai-chatbot-for-students-queries-
print("Also try Visualize to understand code.")
from flask import Flask, request, jsonify, render_template_string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

app = Flask(__name__)

# --------------------------------
# 1. STUDENT QUESTION DATASET
# --------------------------------

training_questions = [
    # Admissions
    "How can I get admission?",
    "What is the admission process?",
    "When do admissions start?",
    "What documents are required for admission?",
    "How to apply for college admission?",
    "What is the eligibility for admission?",

    # Courses
    "Which courses are available?",
    "Tell me about engineering courses",
    "What branches are available?",
    "Do you offer computer science?",
    "What subjects are taught?",
    "Tell me about IT course",

    # Fees
    "What is the college fee?",
    "How much are the tuition fees?",
    "Is scholarship available?",
    "How can I pay my fees?",
    "What is the fee structure?",
    "Can I pay fees in installments?",

    # Internships
    "How can I get an internship?",
    "Does college provide internships?",
    "Where can I find internship opportunities?",
    "How to apply for an internship?",
    "Are internships available for students?",

    # Placements
    "What is the placement process?",
    "Does college provide placements?",
    "Which companies visit the campus?",
    "How can I prepare for placements?",
    "What is the placement percentage?",
    "Are campus interviews conducted?",

    # Greeting
    "Hello",
    "Hi",
    "Hey",
    "Good morning",
    "Good afternoon",

    # Contact
    "How can I contact the college?",
    "What is the college contact number?",
    "Where is the college located?",
    "How can I contact administration?",

    # Thanks
    "Thank you",
    "Thanks",
    "That was helpful"
]

training_labels = (
    ["admission"] * 6 +
    ["courses"] * 6 +
    ["fees"] * 6 +
    ["internship"] * 5 +
    ["placements"] * 6 +
    ["greeting"] * 5 +
    ["contact"] * 4 +
    ["thanks"] * 3
)

# Validate dataset before training
if len(training_questions) != len(training_labels):
    raise ValueError("Questions and labels must have equal lengths.")

# --------------------------------
# 2. TRAIN NLP MODEL
# --------------------------------

vectorizer = TfidfVectorizer(
    lowercase=True,
    ngram_range=(1, 2),
    strip_accents="unicode"
)

X = vectorizer.fit_transform(training_questions)

model = LogisticRegression(max_iter=1000)
model.fit(X, training_labels)

# --------------------------------
# 3. RESPONSE DATABASE
# --------------------------------

responses = {
    "admission":
        "For admission information, please visit the college admission office. "
        "You can check eligibility, required documents and application dates.",

    "courses":
        "Our chatbot can provide information about courses and branches. "
        "Please check your college website for the official course list.",

    "fees":
        "For the latest fee structure, scholarships and installment options, "
        "please contact the college accounts department.",

    "internship":
        "Students can explore internship opportunities through the college "
        "training and placement cell, company websites and internship portals.",

    "placements":
        "For placement information, contact your college placement cell. "
        "They can provide company details, eligibility and placement schedules.",

    "greeting":
        "Hello! Welcome to the Student Helpdesk Chatbot. "
        "How can I help you today?",

    "contact":
        "Please visit your college's official website for its verified "
        "address and contact details.",

    "thanks":
        "You're welcome! Feel free to ask me another question."
}

# --------------------------------
# 4. CHATBOT FUNCTION
# --------------------------------

def chatbot_response(user_message):

    if not isinstance(user_message, str) or not user_message.strip():
        return "Please enter a valid question."

    user_message = user_message.strip()

    try:
        user_vector = vectorizer.transform([user_message])

        probabilities = model.predict_proba(user_vector)[0]

        best_index = probabilities.argmax()
        confidence = probabilities[best_index]
        intent = model.classes_[best_index]

        # Unknown question handling
        if confidence < 0.30:
            return (
                "Sorry, I could not understand your question. "
                "Please ask about admissions, courses, fees, "
                "internships or placements."
            )

        return responses.get(
            intent,
            "Sorry, I could not find a suitable answer."
        )

    except Exception as error:
        app.logger.exception("Chatbot prediction error")
        return "Sorry, something went wrong. Please try again."


# --------------------------------
# 5. CHATBOT WEBSITE
# --------------------------------

HTML = """
<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Student AI Chatbot</title>

    <style>

        * {
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #eaf2f8;
            text-align: center;
            margin: 0;
        }

        .container {
            width: 90%;
            max-width: 500px;
            margin: 40px auto;
            background: white;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 4px 15px #bbb;
        }

        h2 {
            color: #075985;
        }

        #chatbox {
            height: 350px;
            overflow-y: auto;
            border: 1px solid #ddd;
            padding: 10px;
            text-align: left;
            margin-bottom: 15px;
            border-radius: 10px;
        }

        .user {
            background: #dbeafe;
            padding: 10px;
            margin: 8px;
            border-radius: 10px;
            text-align: right;
            overflow-wrap: anywhere;
        }

        .bot {
            background: #dcfce7;
            padding: 10px;
            margin: 8px;
            border-radius: 10px;
            overflow-wrap: anywhere;
        }

        .input-area {
            display: flex;
            gap: 8px;
        }

        input {
            flex: 1;
            min-width: 0;
            padding: 12px;
            border: 1px solid #aaa;
            border-radius: 8px;
        }

        button {
            padding: 12px 18px;
            background: #0284c7;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }

        button:disabled {
            background: #94a3b8;
            cursor: not-allowed;
        }

    </style>

</head>

<body>

<div class="container">

    <h2>🎓 Student AI Chatbot</h2>

    <p>Ask me about admissions, courses, fees and placements.</p>

    <div id="chatbox" aria-live="polite">

        <div class="bot">
            Hello! Welcome to Student Helpdesk.
            How can I help you?
        </div>

    </div>

    <div class="input-area">

        <input
            type="text"
            id="message"
            placeholder="Type your question..."
            autocomplete="off"
        >

        <button id="sendButton" onclick="sendMessage()">
            Send
        </button>

    </div>

</div>

<script>

const input = document.getElementById("message");
const chatbox = document.getElementById("chatbox");
const sendButton = document.getElementById("sendButton");

function addMessage(message, className) {

    const div = document.createElement("div");

    div.className = className;

    // Safe text insertion: prevents HTML injection
    div.textContent = message;

    chatbox.appendChild(div);

    chatbox.scrollTop = chatbox.scrollHeight;
}

async function sendMessage() {

    const message = input.value.trim();

    if (!message) {
        return;
    }

    addMessage(message, "user");

    input.value = "";

    sendButton.disabled = true;

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Server error");
        }

        addMessage(
            data.reply || "Sorry, no response received.",
            "bot"
        );

    } catch (error) {

        console.error("Chat error:", error);

        addMessage(
            "Server error. Please check your connection and try again.",
            "bot"
        );

    } finally {

        sendButton.disabled = false;

        input.focus();

    }

}

input.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});

</script>

</body>
</html>
"""

# --------------------------------
# 6. FLASK ROUTES
# --------------------------------

@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/chat", methods=["POST"])
def chat():

    if not request.is_json:
        return jsonify({
            "error": "Content-Type must be application/json"
        }), 415

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON request"
        }), 400

    message = data.get("message", "")

    if not isinstance(message, str):
        return jsonify({
            "error": "Message must be a string"
        }), 400

    if not message.strip():
        return jsonify({
            "reply": "Please enter a question."
        }), 200

    reply = chatbot_response(message)

    return jsonify({
        "reply": reply
    })


@app.errorhandler(404)
def page_not_found(error):
    return jsonify({
        "error": "Page not found"
    }), 404


@app.errorhandler(500)
def internal_server_error(error):
    return jsonify({
        "error": "Internal server error"
    }), 500


# --------------------------------
# 7. RUN APPLICATION
# --------------------------------

if __name__ == "__main__":

    app.run(
        debug=False,
        host="127.0.0.1",
        port=5000
    )
