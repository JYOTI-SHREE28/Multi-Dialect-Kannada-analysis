import json
from itertools import combinations
from pathlib import Path

ROOT_DICT_PATH = Path("../generated/root_dictionary.json")


def load_root_dictionary():
    with open(ROOT_DICT_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def build_dialect_root_map(root_dict):
    dialect_roots = {}

    for root, dialects in root_dict.items():
        for dialect in dialects:
            dialect_roots.setdefault(dialect, set()).add(root)

    return dialect_roots


def jaccard_similarity(a, b):
    if not a or not b:
        return 0.0
    return round(len(a & b) / len(a | b), 2)


def compute_similarity(dialect_roots):
    results = []

    for d1, d2 in combinations(dialect_roots.keys(), 2):
        score = jaccard_similarity(dialect_roots[d1], dialect_roots[d2])
        results.append((d1, d2, score))

    return sorted(results, key=lambda x: x[2], reverse=True)


if __name__ == "__main__":
    print("\n🟢 Dialect Similarity Analyzer\n")

    root_dict = load_root_dictionary()
    dialect_roots = build_dialect_root_map(root_dict)
    similarities = compute_similarity(dialect_roots)

    for d1, d2, score in similarities:
        print(f"{d1} ↔ {d2} → Similarity: {score}")
