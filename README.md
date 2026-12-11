AI Chatbot for Student Queries
Project type: Minor project
Status: Beginner-friendly demonstration project
1. Introduction
This web-based chatbot answers common student questions about admissions, courses, fees, scholarships, college timings, internships, placements, and contact information.
2. Technologies
Python
Flask
HTML, CSS, JavaScript
Natural Language Processing (NLP)
TF-IDF Vectorizer
Logistic Regression
JSON FAQ dataset
3. Project structure
AI-Chatbot-for-Student-Queries/
├── app.py
├── requirements.txt
├── README.md
├── dataset/
│   └── faqs.json
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
4. Run locally
Python 3.10 or newer is recommended.
pip install -r requirements.txt
python app.py
Open http://127.0.0.1:5000 in a browser.
On Replit, use the Run button. The app listens on the PORT environment variable and on 0.0.0.0.
5. API endpoint
POST /api/chat
JSON request: {"message": "How can I apply for admission?"}
JSON response: {"reply": "..."}
Health check:
GET /health
6. Dataset editing
Edit dataset/faqs.json. Each item has:
tag: intent/category name
patterns: example student questions for that intent
response: answer returned for that intent
Use only verified college information. The current dataset contains sample answers and must be customized before real-world use or final assessment.
After changing the dataset, restart the app so the model retrains from the updated examples.
7. Limitations
This is an intent-classification FAQ chatbot, not a generative AI model. It selects the closest learned intent and returns a prepared answer. Add more varied training examples and test carefully to improve results. Do not treat the sample fee, admission, course, timing, or contact details as official college facts.
8. Future scope
Connect an approved college database
Add multilingual support
Add voice input
Add student login
Add an administrator interface to update FAQs
9. Author
Replace this line with james, second year, IT department.
