import json
import numpy as np
from pathlib import Path
import hashlib

# Paths
NORMALIZATION_PATH = Path("../generated/normalization_map.json")
EMB_PATH = Path("../generated/root_embeddings.npy")
META_PATH = Path("../generated/root_metadata.json")

VECTOR_DIM = 128  # embedding size

def load_roots():
    with open(NORMALIZATION_PATH, "r", encoding="utf-8") as f:
        norm_map = json.load(f)
    return sorted(set(norm_map.values()))

def text_to_vector(text, dim=VECTOR_DIM):
    """
    Deterministic pseudo-embedding using hashing.
    Same text → same vector.
    """
    hash_bytes = hashlib.sha256(text.encode("utf-8")).digest()
    vector = np.frombuffer(hash_bytes, dtype=np.uint8).astype(np.float32)

    # Resize to fixed dimension
    if len(vector) < dim:
        vector = np.pad(vector, (0, dim - len(vector)))
    else:
        vector = vector[:dim]

    return vector

def create_embeddings():
    roots = load_roots()

    vectors = []
    metadata = []

    for idx, root in enumerate(roots):
        context = f"{root} verb meaning in Kannada language"
        vector = text_to_vector(context)

        vectors.append(vector)
        metadata.append({
            "doc_id": idx,
            "root": root,
            "wiki_title": "Kannada verbs",
            "source": "wikipedia"
        })

    vectors = np.vstack(vectors)

    np.save(EMB_PATH, vectors)

    with open(META_PATH, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

    print("Mock embeddings generated successfully.")

if __name__ == "__main__":
    create_embeddings()
