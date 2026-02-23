import json
import numpy as np
import matplotlib.pyplot as plt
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
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return round(len(a & b) / len(a | b), 2)


def build_similarity_matrix(dialect_roots):
    dialects = list(dialect_roots.keys())
    n = len(dialects)

    matrix = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            matrix[i][j] = jaccard_similarity(
                dialect_roots[dialects[i]],
                dialect_roots[dialects[j]]
            )

    return dialects, matrix


def plot_heatmap(dialects, matrix):
    plt.figure(figsize=(8, 6))
    plt.imshow(matrix)
    plt.colorbar(label="Similarity Score")

    plt.xticks(range(len(dialects)), dialects, rotation=45, ha="right")
    plt.yticks(range(len(dialects)), dialects)

    for i in range(len(dialects)):
        for j in range(len(dialects)):
            plt.text(j, i, matrix[i][j], ha="center", va="center")

    plt.title("Kannada Dialect Similarity Matrix")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print("\n🟢 Dialect Similarity Matrix\n")

    root_dict = load_root_dictionary()
    dialect_roots = build_dialect_root_map(root_dict)

    dialects, matrix = build_similarity_matrix(dialect_roots)
    plot_heatmap(dialects, matrix)
