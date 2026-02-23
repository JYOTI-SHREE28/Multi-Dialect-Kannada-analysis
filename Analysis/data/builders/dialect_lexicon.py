import pandas as pd
import json
import os

# ---------- PATHS ----------
CSV_PATH = "../raw/dialect_sentences.csv"
OUTPUT_PATH = "dialect_lexicon.json"


def build_dialect_lexicon(csv_path):
    # Handle encoding issues safely
    df = pd.read_csv(csv_path, encoding="latin1")

    lexicon = {}

    for _, row in df.iterrows():
        dialect = str(row["Dialect"]).strip()

        if dialect not in lexicon:
            lexicon[dialect] = set()

        # Iterate over all columns EXCEPT Dialect
        for col in df.columns:
            if col == "Dialect":
                continue

            value = row[col]

            if pd.notna(value):
                # Split sentence into words (simple tokenizer)
                words = str(value).lower().replace("?", "").replace(",", "").split()
                lexicon[dialect].update(words)

    # Convert set → list (JSON compatible)
    lexicon = {k: sorted(list(v)) for k, v in lexicon.items()}
    return lexicon


if __name__ == "__main__":
    lexicon = build_dialect_lexicon(CSV_PATH)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(lexicon, f, ensure_ascii=False, indent=2)

    print("✅ Dialect lexicon generated successfully!")
    print(f"📁 Saved to: {OUTPUT_PATH}")

    # Optional: preview one dialect
    sample = list(lexicon.keys())[0]
    print(f"\n🔍 Sample dialect: {sample}")
    print(lexicon[sample][:20])
