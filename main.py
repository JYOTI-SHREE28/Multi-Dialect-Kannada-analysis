import re
import csv
import requests

# -----------------------------------------
# 1. Your Dialect Rules
# -----------------------------------------
DIALECT_RULES = {
    "North Kannada": ["ರಿ", "ಅವ್ವ", "ಮ್ಮ", "ಯ್ಯ"],
    "Dharwad / Hubballi Region": ["ಂಗ", "ಂಟ", "ಡ್ಡ", "ಯ್ಯ"],
    "Bagalkot": ["ವ್ರ", "ಬ್ರ", "ಅದು"],
    "Bidar / Kalaburagi Region": ["ನಿ", "ಬ್ವ", "ೊರೆ"],
    "Central Karnataka": ["ವು", "ತಿ", "ನ್ನ", "ತ್ತ"],
    "South Karnataka": ["ಕ್ಕ", "ತ್ತೆ", "ಮ್ಮ"],
    "Mysuru Region": ["ತ್ತೆ", "ಯ್ಯ", "ಕ್ಕ"],
    "Kodagu": ["ಒಂಡ", "ಅಂಡ", "ರೆ", "ಂಡ"],
}

# -----------------------------------------
# Extract Kannada words
# -----------------------------------------
def extract_kannada_words(text):
    print("🔍 BREAKPOINT 1: Extracting Kannada words...")
    words = re.findall(r"[ಅ-ೲ]+", text)
    print(f"📌 Extracted words: {words}")
    return words


# -----------------------------------------
# Classify word using patterns
# -----------------------------------------
def classify_dialect(word):
    print(f"\n🔍 BREAKPOINT 2: Classifying word → {word}")
    for dialect, patterns in DIALECT_RULES.items():
        for p in patterns:
            if p in word:
                print(f"   ✔ MATCH: '{p}' found → {dialect}")
                return dialect
    print("   ❌ No match → Unknown")
    return "Unknown"


# -----------------------------------------
# Fetch meaning from API
# -----------------------------------------
def get_meaning(word):
    print(f"🔍 BREAKPOINT 3: Fetching meaning for → {word}")
    url = f"https://glosbe.com/gapi/translate?from=kn&dest=en&format=json&phrase={word}"

    try:
        response = requests.get(url)
        data = response.json()

        if "tuc" in data and len(data["tuc"]) > 0:
            meaning = data["tuc"][0].get("phrase", {}).get("text", "")
            if meaning:
                print(f"   ✔ Meaning found: {meaning}")
                return meaning

        print("   ❌ Meaning not found")
        return "Meaning not found"

    except:
        print("   ❌ Meaning fetch error...")
        return "Meaning not found"


# -----------------------------------------
# Main document processor
# -----------------------------------------
def process_document(input_file, output_csv="output.csv"):
    print(f"\n📂 BREAKPOINT 0: Reading input file → {input_file}\n")

    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    words = extract_kannada_words(content)

    word_map = {}

    for w in words:
        print(f"\n-----------------------------------------")
        print(f"🔍 BREAKPOINT 4: Processing word → {w}")

        if w not in word_map:
            dialect = classify_dialect(w)
            meaning = get_meaning(w)

            word_map[w] = {
                "dialect": dialect,
                "meaning": meaning,
                "repeats": []
            }
        else:
            print(f"   ↪ Word already exists → Adding to repeats")
            word_map[w]["repeats"].append(w)

    print("\n📝 BREAKPOINT 5: Writing to CSV...\n")

    with open(output_csv, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Word", "Dialect", "Meaning", "Repeated Occurrences"])

        for w, info in word_map.items():
            writer.writerow([
                w,
                info["dialect"],
                info["meaning"],
                ", ".join(info["repeats"])
            ])

            print(f"   ✔ Saved: {w} → {info['dialect']} | repeats={len(info['repeats'])}")

    print(f"\n✅ DONE — Output saved to {output_csv}")


# -----------------------------------------
# Run
# -----------------------------------------
if __name__ == "__main__":
    process_document("input.txt")
