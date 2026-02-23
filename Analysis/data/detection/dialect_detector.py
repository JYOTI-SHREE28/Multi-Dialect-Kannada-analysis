import json
import re
from pathlib import Path

LEXICON_PATH = Path("../generated/dialect_lexicon.json")


def tokenize(text):
    return re.findall(r"[a-zA-Z]+", text.lower())


def detect_dialect(user_input):
    with open(LEXICON_PATH, "r", encoding="utf-8") as f:
        dialect_lexicon = json.load(f)

    tokens = tokenize(user_input)

    scores = {}
    matched_words = {}

    for dialect, words in dialect_lexicon.items():
        word_set = set(words)
        matches = [w for w in tokens if w in word_set]

        if matches:
            scores[dialect] = len(matches)
            matched_words[dialect] = matches

    if not scores:
        return None, 0.0, []

    best_dialect = max(scores, key=scores.get)
    confidence = scores[best_dialect] / len(tokens)

    return best_dialect, round(confidence, 2), matched_words[best_dialect]


if __name__ == "__main__":
    print("\n🟢 Kannada Dialect Detector\n")
    user_input = input("Enter sentence (Roman Kannada): ")

    dialect, confidence, matches = detect_dialect(user_input)

    if dialect:
        print("\n✅ Detected Dialect:", dialect)
        print("📊 Confidence:", confidence)
        print("🔍 Matched Words:", matches)
    else:
        print("\n❌ Could not detect dialect")
