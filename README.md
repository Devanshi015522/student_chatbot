# AI Chatbot for Student Support Service

A working prototype of an AI-powered chatbot that answers common student
queries (admissions, fees, exams, library, hostel, results, complaints) for
a college support desk.

## How it works (for your project report)

- **NLP technique:** TF-IDF (Term Frequency–Inverse Document Frequency)
  vectorization + cosine similarity. Every training phrase in
  `chatbot/intents.json` is converted into a TF-IDF vector. When a student
  types a question, it's vectorized the same way and compared against all
  training phrases using cosine similarity — the closest match's intent
  "wins," and a reply is chosen from that intent's response list.
- **Why this approach:** it's a classic, explainable retrieval-based NLP
  method — good for demonstrating text vectorization and similarity
  scoring in an academic project, and it runs fully offline (no API key,
  no internet needed).
- **Confidence threshold:** if the best match scores below 0.30, the bot
  returns a fallback ("I'm not sure I understood that…") instead of
  guessing — this avoids confidently wrong answers.
- **Architecture:**
  - `chatbot/intents.json` — the training dataset (intents, sample
    phrases, and responses)
  - `chatbot/model.py` — the NLP engine (TF-IDF + cosine similarity)
  - `app.py` — Flask backend exposing `/chat` (POST) and `/history` (GET)
  - `templates/index.html`, `static/style.css`, `static/script.js` — the
    chat web interface

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## Testing from the command line (optional)

```bash
python chatbot/model.py
```

This starts a plain-text chat loop in the terminal without needing Flask —
useful for quickly demoing the NLP logic alone.

## Extending it (ideas for your report's "Future Scope" section)

- Swap TF-IDF for sentence embeddings (e.g. `sentence-transformers`) for
  better semantic matching.
- Persist `conversation_log` to a real database (SQLite/PostgreSQL)
  instead of an in-memory list.
- Add authentication so responses can be personalized per student
  (e.g. "your result" pulling from a student records database).
- Connect `contact_human` intent to a live ticketing system or email
  API instead of a static message.
- Add multi-language support for regional languages.

## Project structure

```
student_chatbot/
├── app.py                 # Flask backend
├── requirements.txt
├── chatbot/
│   ├── model.py            # TF-IDF + cosine similarity NLP engine
│   └── intents.json        # Training data (intents/patterns/responses)
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```
