import pandas as pd
import json
from pathlib import Path

# This points to Analysis/data
DATA_DIR = Path(__file__).resolve().parents[1]

CSV_PATH = DATA_DIR / "raw" / "dialect_words.csv"
OUT_PATH = DATA_DIR / "generated" / "normalization_map.json"

def build_normalization():
    df = pd.read_csv(CSV_PATH, encoding="utf-8")

    normalization_map = {}

    for _, row in df.iterrows():
        dialect_word = str(row["dialectswords"]).strip().lower()
        root_word = str(row["Root Word (Formal Kannada)"]).strip().lower()

        if dialect_word and root_word:
            normalization_map[dialect_word] = root_word

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(normalization_map, f, ensure_ascii=False, indent=2)

    print("✅ normalization_map.json generated")

if __name__ == "__main__":
    build_normalization()
