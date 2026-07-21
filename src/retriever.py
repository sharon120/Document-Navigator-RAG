import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

# Load the same embedding model used during indexing
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index
index = faiss.read_index("embeddings/faiss.index")

# Load metadata
with open("embeddings/metadata.pkl", "rb") as f:
    metadata = pickle.load(f)


def retrieve(query, top_k=3):
    # Convert query to embedding
    query_embedding = model.encode([query]).astype("float32")

    # Search FAISS
    distances, indices = index.search(query_embedding, top_k)

    results = []

    for score, idx in zip(distances[0], indices[0]):
        chunk = metadata[idx]

        results.append({
            "chunk_id": chunk["chunk_id"],
            "filename": chunk["filename"],
            "page": chunk["page"],
            "text": chunk["text"],
            "distance": float(score)
        })

    return results