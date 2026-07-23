import streamlit as st
from pathlib import Path
import pickle
import time

from src.retriever import retrieve
from src.answer_generator import generate_answer
from src.confidence import check_confidence
from src.upload_handler import save_uploaded_pdf
from rebuild_index import rebuild_index

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Document Navigator",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# LOAD CSS
# --------------------------------------------------

try:
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.markdown("""
# 📄 Document Navigator
### AI-Powered Transparent RAG Assistant
""")

st.divider()

left, right = st.columns([1, 2])

# ==================================================
# LEFT PANEL
# ==================================================

with left:

    st.subheader("📂 Upload Document")

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        save_uploaded_pdf(uploaded_file)

        with st.spinner("Uploading and rebuilding FAISS index..."):
            rebuild_index()

        st.success("✅ PDF uploaded and indexed successfully!")

    st.divider()

    pdf_count = len(list(Path("data/pdfs").glob("*.pdf")))

    try:
        with open("embeddings/metadata.pkl", "rb") as f:
            metadata = pickle.load(f)

        chunk_count = len(metadata)

    except:
        chunk_count = 0

    st.subheader("🖥️ System Status")

    st.success("🟢 Online")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("📄 PDFs", pdf_count)
        st.metric("🧩 Chunks", chunk_count)

    with col2:
        st.metric("🧠 Model", "MiniLM-L6-v2")
        st.metric("📚 Index", "Loaded")

    st.divider()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()
# ==================================================
# RIGHT PANEL
# ==================================================

with right:

    st.subheader("💬 AI Assistant")

    # ----------------------------------------------
    # Display Previous Conversation
    # ----------------------------------------------

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # ----------------------------------------------
    # Ask Question
    # ----------------------------------------------

    question = st.chat_input(
        "Ask a question about your uploaded documents..."
    )

    if question:

        # Display User Message
        with st.chat_message("user"):
            st.markdown(question)

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        # ------------------------------------------
        # Search Documents
        # ------------------------------------------

        with st.spinner(
            "Searching documents...\nRetrieving relevant chunks..."
        ):

            start = time.time()
            results = retrieve(question, top_k=5)
            end = time.time()

            st.write("### Debug Results")

            for i, r in enumerate(results):
                st.write(
                    f"{i+1}. {r['filename']} | Page {r['page']} | Distance {r['distance']:.4f}"
                )
                st.code(r["text"][:400])

            answer, citation = generate_answer(question, results)

            confidence = check_confidence(results)

        # ------------------------------------------
        # Final Answer
        # ------------------------------------------

        if confidence == "LOW":

            final_answer = (
                "I couldn't find sufficient evidence in the indexed documents."
            )

            citation = "N/A"

        else:

            final_answer = answer

        # Save Assistant Message

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": final_answer
            }
        )

        # Display Assistant Message

        with st.chat_message("assistant"):
            st.markdown(final_answer)

        st.divider()
        # ==================================================
        # CITATION
        # ==================================================

        st.subheader("📌 Source")

        if citation != "N/A":

            st.info(
                f"""
**Document:** {results[0]['filename']}

**Page:** {results[0]['page']}

**Citation:** {citation}
"""
            )

        else:

            st.error("No citation available.")

        # ==================================================
        # CONFIDENCE
        # ==================================================

        st.subheader("📊 Confidence")

        if confidence == "HIGH":

            st.success("🟢 HIGH CONFIDENCE")

        elif confidence == "MEDIUM":

            st.warning("🟡 MEDIUM CONFIDENCE")

        else:

            st.error("🔴 LOW CONFIDENCE")

        st.caption(f"⏱ Retrieval Time: {(end-start)*1000:.2f} ms")

        # ==================================================
        # RETRIEVAL TRACE
        # ==================================================

        st.subheader("🔍 Retrieval Trace")

        for i, item in enumerate(results, start=1):

            with st.expander(f"Result {i}: {item['filename']} | Page {item['page']}"):

                st.write(f"**Chunk ID:** {item['chunk_id']}")
                st.write(f"**Distance:** {item['distance']:.4f}")

                st.write("**Preview:**")
                st.info(item["text"])

st.divider()

st.caption(
    "Document Navigator • Final Year Capstone Project • Retrieval-Augmented Generation (RAG)"
)