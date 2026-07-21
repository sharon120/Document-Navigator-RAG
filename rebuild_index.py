from src.pdf_loader import load_pdfs
from src.chunker import chunk_documents
from src.embedder import create_embeddings
from src.vector_store import build_faiss_index


def rebuild_index():
    print("Loading PDFs...")

    documents = load_pdfs("data/pdfs")

    print(f"Documents Loaded: {len(documents)}")

    print("Chunking documents...")

    chunks = chunk_documents(documents)

    print(f"Chunks Created: {len(chunks)}")

    print("Creating embeddings...")

    embeddings = create_embeddings(chunks)

    print("Building FAISS index...")

    build_faiss_index(embeddings, chunks)

    print("Index rebuilt successfully!")


if __name__ == "__main__":
    rebuild_index()