import faiss
import json
import numpy as np
from pathlib import Path

# Paths
INDEX_PATH = Path("../generated/faiss_index.bin")
META_PATH = Path("../generated/root_metadata.json")
EMB_PATH = Path("../generated/root_embeddings.npy")

def search_similar_roots(root_word, top_k=5):
    # Load FAISS index
    index = faiss.read_index(str(INDEX_PATH))

    # Load metadata & embeddings
    with open(META_PATH, "r", encoding="utf-8") as f:
        metadata = json.load(f)

    embeddings = np.load(EMB_PATH)

    # Find embedding of input root
    root_to_idx = {m["root"]: i for i, m in enumerate(metadata)}

    if root_word not in root_to_idx:
        print(f"Root '{root_word}' not found in index")
        return

    query_vec = embeddings[root_to_idx[root_word]].reshape(1, -1)

    # Search
    distances, indices = index.search(query_vec, top_k)

    print(f"\nTop {top_k} similar roots for '{root_word}':")
    for idx, dist in zip(indices[0], distances[0]):
        print(f"- {metadata[idx]['root']} (distance={dist:.4f})")

if __name__ == "__main__":
    user_root = input("Enter normalized root word: ").strip().lower()
    search_similar_roots(user_root)
