import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.retriever import retrieve
from src.answer_generator import generate_answer

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Evaluation Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Evaluation Dashboard")
st.caption("Performance Analysis of the Transparent RAG Assistant")

# -----------------------------
# Load CSV
# -----------------------------
try:
    df = pd.read_csv("evaluation_results.csv")

    st.success("✅ Evaluation dataset loaded successfully!")

    # -----------------------------
    # Dataset Summary
    # -----------------------------
    total_questions = len(df)
    total_documents = df["gold_citation"].nunique()
    total_keyphrases = df["gold_key_phrase"].count()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📝 Total Questions", total_questions)

    with col2:
        st.metric("📄 Documents Covered", total_documents)

    with col3:
        st.metric("🔑 Key Phrases", total_keyphrases)

    st.divider()

    # -----------------------------
    # Dataset Table
    # -----------------------------
    st.subheader("📋 Ground Truth Evaluation Dataset")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # -----------------------------
    # Questions per Document
    # -----------------------------
    st.subheader("📊 Questions per Document")

    document_counts = (
        df["gold_citation"]
        .str.split(":")
        .str[0]
        .value_counts()
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.bar(document_counts.index, document_counts.values)

    ax.set_xlabel("Document")
    ax.set_ylabel("Questions")
    ax.set_title("Questions per Document")

    plt.xticks(rotation=45, ha="right")

    st.pyplot(fig)

    st.divider()

    # -----------------------------
    # Pie Chart
    # -----------------------------
    st.subheader("🥧 Dataset Distribution")

    fig2, ax2 = plt.subplots(figsize=(7, 7))

    ax2.pie(
        document_counts.values,
        labels=document_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax2.axis("equal")

    st.pyplot(fig2)

    st.divider()

    # -----------------------------
    # Documents Covered
    # -----------------------------
    st.subheader("📚 Documents Included")

    docs = sorted(
        df["gold_citation"]
        .str.split(":")
        .str[0]
        .unique()
    )

    for doc in docs:
        st.write("📄", doc)

    st.divider()

    # -----------------------------
    # Sample Questions
    # -----------------------------
    st.subheader("💬 Sample Evaluation Questions")

    for i, row in df.iterrows():

        with st.expander(f"{row['id']} - {row['question']}"):

            st.write("**Expected Citation:**")
            st.info(row["gold_citation"])

            st.write("**Expected Key Phrase:**")
            st.success(row["gold_key_phrase"])

    st.divider()

    st.header("🤖 Automatic RAG Evaluation")

    results = []

    top1_correct_count = 0
    hit3_count = 0
    answer_correct_count = 0
    total_distance = 0

    for _, row in df.iterrows():

        question = row["question"]
        gold = row["gold_citation"]
        expected_phrase = row["gold_key_phrase"]

        retrieved = retrieve(question, top_k=3)
        answer, citation = generate_answer(retrieved)

        if retrieved:

            predicted = f"{retrieved[0]['filename']}:{retrieved[0]['page']}"

            top3 = [
                f"{item['filename']}:{item['page']}"
                for item in retrieved
            ]

            avg_distance = sum(
                item["distance"] for item in retrieved
            ) / len(retrieved)

        else:

            predicted = "No Result"
            top3 = []
            avg_distance = 0

        total_distance += avg_distance

        top1_correct = predicted == gold
        hit_at_3 = gold in top3

        answer_correct = False

        if answer:
            answer_correct = (
                expected_phrase.lower().strip()
                in answer.lower().strip()
            )

        if top1_correct:
            top1_correct_count += 1

        if hit_at_3:
            hit3_count += 1

        if answer_correct:
            answer_correct_count += 1

        retrieved_docs = ", ".join(top3)

        results.append({
            "Question": question,
            "Expected Citation": gold,
            "Top-1": predicted,
            "Top-3 Retrieved": retrieved_docs,
            "Answer": answer,
            "Hit@3": "✅" if hit_at_3 else "❌",
            "Top-1 Correct": "✅" if top1_correct else "❌",
            "Answer Correct": "✅" if answer_correct else "❌",
            "Avg Distance": round(avg_distance, 4)
        })

    results_df = pd.DataFrame(results)

    total = len(df)

    if total > 0:
        top1_accuracy = (top1_correct_count / total) * 100
        hit_rate = (hit3_count / total) * 100
        answer_accuracy = (answer_correct_count / total) * 100
        average_distance = total_distance / total
    else:
        top1_accuracy = 0
        hit_rate = 0
        answer_accuracy = 0
        average_distance = 0

    st.subheader("📈 Retrieval Performance")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Top-1 Accuracy", f"{top1_accuracy:.2f}%")

    with c2:
        st.metric("Hit Rate@3", f"{hit_rate:.2f}%")

    with c3:
        st.metric("Answer Accuracy", f"{answer_accuracy:.2f}%")

    with c4:
        st.metric("Avg Distance", f"{average_distance:.3f}")

    st.subheader("📋 Evaluation Results")

    st.dataframe(
        results_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("📌 Summary")

    overall_score = (
        top1_accuracy +
        hit_rate +
        answer_accuracy
    ) / 3

    if overall_score >= 90:
        st.success("Excellent RAG performance.")

    elif overall_score >= 75:
        st.warning("Good RAG performance. Minor improvements possible.")

    else:
        st.error("RAG performance needs improvement.")

    performance = pd.DataFrame({
        "Metric": [
            "Top-1 Accuracy",
            "Hit Rate@3",
            "Answer Accuracy"
        ],
        "Value": [
            top1_accuracy,
            hit_rate,
            answer_accuracy
        ]
    })

    st.subheader("📊 Performance Comparison")

    st.bar_chart(
        performance.set_index("Metric")
    )

except FileNotFoundError:
    st.error("❌ evaluation_results.csv not found!")

except Exception as e:
    st.error(f"Error loading dataset: {e}")