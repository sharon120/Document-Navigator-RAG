import faiss
import numpy as np
import pickle
from pathlib import Path

def build_faiss_index(embeddings, chunks):
    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    Path("embeddings").mkdir(exist_ok=True)

    faiss.write_index(index, "embeddings/faiss.index")

    with open("embeddings/metadata.pkl", "wb") as f:
        pickle.dump(chunks, f)

    print("\nFAISS index saved successfully!")
    print("Metadata saved successfully!")