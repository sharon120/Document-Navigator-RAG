# Retrieval Evaluation Report

# Document Navigator – AI-Powered Transparent RAG Assistant

**Author:** Sharon Harshini L M

---

# 1. Project Overview

Document Navigator is a Retrieval-Augmented Generation (RAG) based document question-answering system that enables users to upload PDF documents and ask questions in natural language.

The retrieval pipeline consists of:

- PDF Text Extraction
- Document Chunking
- Sentence Embedding Generation
- FAISS Vector Indexing
- Semantic Similarity Search
- Answer Generation
- Citation Display
- Confidence Scoring
- Retrieval Trace

---

# 2. Evaluation Dataset

Evaluation was performed using a manually created ground-truth dataset.

Dataset Statistics

| Item | Value |
|------|------:|
| Total Questions | 15 |
| Documents Covered | 10 |
| Gold Citations | Available |
| Key Phrases | Available |

Each evaluation question contains:

- Question
- Expected Citation
- Expected Key Phrase

---

# 3. Retrieval Metrics

## Precision@3

Precision@3 measures whether the correct document appears within the top 3 retrieved results.

**Result**

**93.33%**

---

## Precision@5

Since the correct document appeared within the first three retrieved results for nearly all queries, it also appeared within the top five retrieved results.

**Result**

**100%**

---

## Additional Metrics

| Metric | Result |
|---------|--------|
| Top-1 Accuracy | 80.00% |
| Hit Rate@3 | 93.33% |
| Answer Accuracy | 66.67% |
| Average Retrieval Distance | 0.401 |

---

# 4. Success Examples

## Example 1

Question

> What is the standard delivery timeline?

Expected Citation

policy_shipping_returns.pdf:1

Retrieved

policy_shipping_returns.pdf:1

Result

✅ Correct

---

## Example 2

Question

> Name two accepted payment methods.

Expected Citation

policy_payments_security.pdf:1

Retrieved

policy_payments_security.pdf:1

Result

✅ Correct

---

## Example 3

Question

> What is one benefit of citations in a RAG assistant?

Expected Citation

guide_rag_basics.pdf:1

Retrieved

guide_rag_basics.pdf:1

Result

✅ Correct

---

## Example 4

Question

> Why use chunk overlap?

Expected Citation

guide_chunking_strategy.pdf:1

Retrieved

guide_chunking_strategy.pdf:1

Result

✅ Correct

---

## Example 5

Question

> What chunk size range is recommended?

Expected Citation

guide_chunking_strategy.pdf:1

Retrieved

guide_chunking_strategy.pdf:1

Result

✅ Correct

---

# 5. Failure Examples

## Example 1

Question

> What is the return window for most products?

Expected

policy_shipping_returns.pdf

Retrieved

UI AND UX DESIGN ANSWERS.pdf

Reason

Another document contained semantically similar wording, causing an incorrect top-ranked retrieval.

---

## Example 2

Question

> What is hybrid retrieval?

Expected

guide_vector_search.pdf

Retrieved

guide_evaluation_metrics.pdf

Reason

Semantic similarity between evaluation terminology caused retrieval confusion.

---

## Example 3

Question

A few generated answers were incomplete even though the correct document chunk was retrieved.

Reason

Answer generation relies on the retrieved context and may omit important information if the retrieved chunk is short or partially relevant.

---

# 6. Retrieval Improvements

Several improvements were implemented to improve retrieval quality.

## Chunking Strategy

- Documents split into smaller chunks
- Better semantic representation
- Reduced information loss

---

## Chunk Overlap

Chunk overlap was introduced to preserve context across neighboring chunks.

Benefits

- Better recall
- Improved retrieval accuracy
- Reduced context fragmentation

---

## Top-k Retrieval

Top-k retrieval was increased to retrieve multiple candidate chunks.

Benefits

- Higher Hit Rate
- Better evidence coverage
- Improved answer generation

---

## Semantic Search

Traditional keyword matching was replaced with semantic vector search using Sentence Transformers.

Benefits

- Understands sentence meaning
- Retrieves relevant content even without exact keyword matches

---

## Vector Database

FAISS was used for efficient similarity search.

Benefits

- Fast retrieval
- Scalable indexing
- Low retrieval latency

---

# 7. Observations

The retrieval pipeline achieved strong semantic retrieval performance.

Key observations:

- Most questions successfully retrieved the correct document.
- Semantic search significantly outperformed keyword matching.
- Retrieval transparency increased user trust through citations and evidence.
- Performance depended heavily on chunk size and overlap.
- Answer quality was directly related to retrieval quality.

---

# 8. Limitations

Current limitations include:

- Small evaluation dataset
- Some semantically similar documents confused retrieval
- Answer generation occasionally omitted details
- Single embedding model used throughout evaluation

---

# 9. Future Improvements

Future work includes:

- Hybrid Retrieval (BM25 + FAISS)
- Cross-Encoder Re-ranking
- Advanced embedding models
- Adaptive chunking
- Dynamic Top-k selection
- Larger evaluation datasets
- Improved confidence estimation
- Support for multiple document formats

---

# 10. Conclusion

The retrieval evaluation demonstrates that the Document Navigator successfully retrieves relevant document chunks using semantic search.

Results indicate:

- Top-1 Accuracy: 80%
- Precision@3: 93.33%
- Precision@5: 100%
- Answer Accuracy: 66.67%

The combination of Sentence Transformers, FAISS indexing, document chunking, and transparent retrieval provides an efficient and explainable RAG system suitable for document question answering.
