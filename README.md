# 📚 Document Navigator – Transparent RAG Assistant

A Retrieval-Augmented Generation (RAG) based document question answering system that allows users to upload PDF documents, ask natural language questions, and receive accurate answers with citations and confidence scores.

---
## 🚀 Live Demo

🔗 https://document-navigator-rag-r6xidrzsbbjwdmpscbhzqu.streamlit.app/

## Features
- PDF Upload
- Semantic Search
- Citation-based Answers
- Confidence Score
- Retrieval Trace
- Evaluation Dashboard
## 📖 Project Overview

Document Navigator is an AI-powered assistant that helps users search information from PDF documents.

Instead of searching manually, users can ask questions in natural language.

The system:

- Extracts text from uploaded PDFs
- Splits documents into chunks
- Converts chunks into vector embeddings
- Stores embeddings in FAISS
- Retrieves the most relevant chunks
- Generates answers with source citations
- Displays confidence scores
- Provides an evaluation dashboard

---

## 🚀 Features

- 📄 PDF Upload
- ✂️ Automatic Text Chunking
- 🧠 SentenceTransformer Embeddings
- 🔍 FAISS Vector Search
- 🤖 Retrieval-Augmented Question Answering
- 📌 Source Citation
- 📈 Confidence Score
- 🔍 Retrieval Trace
- 📊 Evaluation Dashboard
- 📚 Automatic Re-indexing

---

## 🛠 Technologies Used

- Python
- Streamlit
- SentenceTransformers
- FAISS
- PyPDF2
- Pandas
- Matplotlib
- NumPy

---

## 📂 Project Structure

```
DocumentNavigator/
│
├── app.py
├── rebuild_index.py
├── evaluation_results.csv
│
├── data/
│   └── pdfs/
│
├── embeddings/
│   ├── faiss.index
│   └── metadata.pkl
│
├── src/
│   ├── pdf_loader.py
│   ├── chunker.py
│   ├── embedder.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── answer_generator.py
│   ├── confidence.py
│   └── upload_handler.py
│
├── pages/
│   └── 1_Evaluation.py
│
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone <repository_url>
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Build the FAISS index

```bash
python rebuild_index.py
```

Run Streamlit

```bash
streamlit run app.py
```

---

## 📊 Evaluation Metrics

The system evaluates retrieval performance using:

- Top-1 Accuracy
- Hit Rate@3
- Answer Accuracy
- Average Retrieval Distance

---

## 🏗 System Architecture

(Add the architecture diagram here.)

---

## 📷 Screenshots

Include screenshots of:

- Home Page
- Chat Interface
- Retrieval Trace
- PDF Upload
- Evaluation Dashboard

---

## 📌 Future Enhancements

- OCR support for scanned PDFs
- Multi-document collections
- Hybrid keyword + semantic search
- LLM-based answer generation
- Multi-language support

---

## 👨‍💻 Author

Sharon Harshini

Final Year B.E. Computer Science Engineering
