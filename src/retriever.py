import faiss
import pickle
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def retrieve(query, top_k=3):
    index = faiss.read_index("embeddings/faiss.index")

    with open("embeddings/metadata.pkl", "rb") as f:
        metadata = pickle.load(f)

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    ).astype("float32")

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

    print("\n===== Retrieved Chunks =====")
    for r in results:
        print(f"File: {r['filename']}")
        print(f"Page: {r['page']}")
        print(f"Distance: {r['distance']}")
        print(f"Preview: {r['text'][:200]}")
        print("-" * 40)

    return results