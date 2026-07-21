from src.retriever import retrieve
from src.answer_generator import generate_answer
from src.confidence import check_confidence

# Get user question
question = input("Ask a question: ")

# Retrieve top matching chunks
results = retrieve(question)

# Generate answer and citation
answer, citation = generate_answer(results)

# Check confidence
confidence = check_confidence(results)

# Display Question
print("\n" + "=" * 70)
print("QUESTION")
print("=" * 70)
print(question)

# Display Answer
print("\n" + "=" * 70)
print("ANSWER")
print("=" * 70)

if confidence == "LOW":
    print("I couldn't find sufficient evidence in the indexed documents.")
    print("Please ask a question related to the uploaded PDFs.")
    citation = "N/A"
else:
    print(answer)

# Display Citation and Confidence
print("\nCitation:", citation)
print("Confidence:", confidence)

# Display Retrieval Trace
print("\n" + "=" * 70)
print("RETRIEVAL TRACE")
print("=" * 70)

for i, result in enumerate(results, start=1):
    print(f"\nRank {i}")
    print(f"Chunk ID : {result['chunk_id']}")
    print(f"File     : {result['filename']}")
    print(f"Page     : {result['page']}")
    print(f"Distance : {result['distance']:.4f}")
    print("Text:")
    print(result["text"])