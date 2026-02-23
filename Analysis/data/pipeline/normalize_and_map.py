import json
import re
from pathlib import Path

NORM_PATH = Path("../generated/normalization_map.json")
ROOT_PATH = Path("../generated/root_dictionary.json")


def tokenize(text):
    return re.findall(r"[a-zA-Z]+", text.lower())


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize_tokens(tokens, norm_map):
    return [norm_map.get(t, t) for t in tokens]


def map_to_roots(normalized_tokens, root_dict):
    mapping = {}

    for token in normalized_tokens:
        if token in root_dict:
            mapping[token] = root_dict[token]

    return mapping


if __name__ == "__main__":
    print("\n🟢 Kannada Normalization + Root Mapper\n")

    sentence = input("Enter sentence (Roman Kannada): ")

    tokens = tokenize(sentence)

    norm_map = load_json(NORM_PATH)
    root_dict = load_json(ROOT_PATH)

    normalized = normalize_tokens(tokens, norm_map)
    root_mapping = map_to_roots(normalized, root_dict)

    print("\n🔹 Tokens       :", tokens)
    print("🔹 Normalized   :", normalized)

    if root_mapping:
        print("\n🔹 Root Mapping:")
        for root, dialects in root_mapping.items():
            print(f"  {root} → {dialects}")
    else:
        print("\n❌ No root words detected")
