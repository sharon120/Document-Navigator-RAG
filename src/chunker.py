from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_documents(documents, chunk_size=500, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = []

    chunk_id = 1

    for doc in documents:
        split_text = splitter.split_text(doc["text"])

        for text in split_text:
            chunks.append({
                "chunk_id": chunk_id,
                "filename": doc["filename"],
                "page": doc["page"],
                "text": text
            })

            chunk_id += 1

    return chunks