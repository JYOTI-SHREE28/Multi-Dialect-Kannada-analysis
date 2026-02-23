import requests
from bs4 import BeautifulSoup
import re
import random

URLS = [
    "https://kn.wikipedia.org/wiki/ಕನ್ನಡ",
    "https://kn.wikipedia.org/wiki/ಧಾರವಾಡ",
    "https://kn.wikipedia.org/wiki/ಮೈಸೂರು",
    "https://kn.wikipedia.org/wiki/ಉತ್ತರ_ಕರ್ನಾಟಕ",
    "https://kn.wikipedia.org/wiki/ದಕ್ಷಿಣ_ಕರ್ನಾಟಕ",
    "https://kn.wikipedia.org/wiki/ಹುಬ್ಬಳ್ಳಿ",
    "https://kn.wikipedia.org/wiki/ಬೆಂಗಳೂರು",
    "https://kn.wikipedia.org/wiki/ಗ್ರಾಮ",
    "https://kn.wikipedia.org/wiki/ಜನಜೀವನ"
]

def extract_kannada_words(text):
    return re.findall(r'[\u0C80-\u0CFF]{2,}', text)

all_words = []

for url in URLS:
    try:
        print(f"Fetching from: {url}")
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)

        soup = BeautifulSoup(response.content, "html.parser")
        paragraphs = soup.find_all("p")

        page_text = " ".join(p.get_text() for p in paragraphs)
        words = extract_kannada_words(page_text)

        print(f"  → Kannada words found: {len(words)}")
        all_words.extend(words)

    except Exception as e:
        print("Error:", e)

# -----------------------------
# SAFETY CHECK
# -----------------------------
if len(all_words) == 0:
    raise ValueError("No Kannada words extracted. Check internet or page access.")

TARGET_SIZE = 2200

# Allow repetition for frequency-based word cloud
while len(all_words) < TARGET_SIZE:
    all_words.extend(all_words)

random.shuffle(all_words)
final_words = all_words[:TARGET_SIZE]

print("Total Kannada words collected:", len(final_words))

with open("kannada_words_dataset.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(final_words))

print("Saved to kannada_words_dataset.txt")
