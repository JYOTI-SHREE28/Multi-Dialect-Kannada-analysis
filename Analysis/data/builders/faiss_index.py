import faiss
import numpy as np
from pathlib import Path

# Paths
EMB_PATH = Path("../generated/root_embeddings.npy")
INDEX_PATH = Path("../generated/faiss_index.bin")

def build_faiss_index():
    embeddings = np.load(EMB_PATH).astype("float32")

    dim = embeddings.shape[1]
    print("Embedding dimension:", dim)

    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    faiss.write_index(index, str(INDEX_PATH))

    print("FAISS index created successfully")
    print("Total vectors indexed:", index.ntotal)

if __name__ == "__main__":
    build_faiss_index()
