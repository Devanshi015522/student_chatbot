"""
Core NLP engine for the Student Support Chatbot.

Approach: TF-IDF vectorization + cosine similarity intent matching.
This is a lightweight, explainable, retrieval-based NLP technique
(no external API / internet required) -- well suited for an
academic project since every step can be explained and inspected.
"""
import json
import os
import random
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

INTENTS_PATH = os.path.join(os.path.dirname(__file__), "intents.json")
CONFIDENCE_THRESHOLD = 0.30  # below this, we fall back to a clarifying response


def _clean(text: str) -> str:
    """Lowercase and strip punctuation for consistent matching."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text.strip()


class StudentSupportChatbot:
    def __init__(self, intents_path: str = INTENTS_PATH):
        with open(intents_path, "r", encoding="utf-8") as f:
            self.data = json.load(f)["intents"]

        # Flatten (pattern -> tag) pairs for training the vectorizer
        self.patterns = []
        self.tags = []
        for intent in self.data:
            for pattern in intent["patterns"]:
                self.patterns.append(_clean(pattern))
                self.tags.append(intent["tag"])

        self.vectorizer = TfidfVectorizer()
        self.pattern_vectors = self.vectorizer.fit_transform(self.patterns)

        self.responses_by_tag = {i["tag"]: i["responses"] for i in self.data}

    def get_response(self, user_message: str):
        """Return (response_text, matched_tag, confidence_score)."""
        cleaned = _clean(user_message)
        if not cleaned:
            return random.choice(self.responses_by_tag["fallback"]), "fallback", 0.0

        user_vec = self.vectorizer.transform([cleaned])
        similarities = cosine_similarity(user_vec, self.pattern_vectors)[0]

        best_idx = similarities.argmax()
        best_score = float(similarities[best_idx])
        best_tag = self.tags[best_idx]

        if best_score < CONFIDENCE_THRESHOLD:
            return random.choice(self.responses_by_tag["fallback"]), "fallback", best_score

        return random.choice(self.responses_by_tag[best_tag]), best_tag, best_score


if __name__ == "__main__":
    # Quick manual test from the command line
    bot = StudentSupportChatbot()
    print("Student Support Chatbot (type 'quit' to exit)")
    while True:
        msg = input("You: ")
        if msg.lower() == "quit":
            break
        reply, tag, score = bot.get_response(msg)
        print(f"Bot [{tag}, conf={score:.2f}]: {reply}")
