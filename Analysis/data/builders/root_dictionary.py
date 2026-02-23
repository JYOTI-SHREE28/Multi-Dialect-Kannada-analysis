import pandas as pd
import json
from collections import defaultdict
from pathlib import Path

CSV_PATH = Path("../raw/dialect_words.csv")
OUTPUT_PATH = Path("../generated/root_dictionary.json")


def build_root_dictionary():
    df = pd.read_csv(CSV_PATH, encoding="utf-8")

    # normalize column names (very important)
    df.columns = [c.strip().lower() for c in df.columns]

    root_dict = defaultdict(lambda: defaultdict(list))

    for _, row in df.iterrows():
        dialect = str(row["dialect region"]).strip()
        dialect_word = str(row["dialectswords"]).strip().lower()
        root_word = str(row["root word (formal kannada)"]).strip().lower()

        if dialect_word and root_word:
            root_dict[root_word][dialect].append(dialect_word)

    # convert defaultdict to dict
    root_dict = {k: dict(v) for k, v in root_dict.items()}

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(root_dict, f, ensure_ascii=False, indent=2)

    print("✅ root_dictionary.json generated successfully")


if __name__ == "__main__":
    build_root_dictionary()
