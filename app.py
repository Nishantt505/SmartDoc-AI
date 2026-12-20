
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from src.config import PROJECT_ROOT, get_settings
from src.rag_pipeline import build_vector_store, answer_question


# Load project settings
load_dotenv(PROJECT_ROOT / ".env")

st.set_page_config(
    page_title="SmartDoc AI",
    page_icon="📚",
    layout="wide"
)


# Simple page styling
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .stButton button {
        border-radius: 8px;
    }

    .stChatMessage {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


settings = get_settings()


# Store information during the session
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "indexed_files" not in st.session_state:
    st.session_state.indexed_files = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "selected_question" not in st.session_state:
    st.session_state.selected_question = None


# Use Ollama as the only AI model
provider = "ollama"


# Function to display PDF sources
def show_sources(sources):

    if sources:
        with st.expander("📚 View Sources"):

            for source in sources:
                file_name = source.get("file", "Unknown PDF")
                page_number = source.get("page", "Unknown")

                st.write(
                    f"📄 **{file_name}** — Page {page_number}"
                )


# Sidebar
with st.sidebar:

    st.title("📚 SmartDoc AI")
    st.caption("Your Personal PDF Assistant")

    st.divider()

    st.subheader("AI Model")

    st.info("Ollama Local AI")

    st.caption(f"Model: {settings.ollama_model}")
    st.caption("No API key required")

    st.divider()

    st.subheader("Your Documents")

    if st.session_state.indexed_files:

        for file_name in st.session_state.indexed_files:
            st.write(f"📄 {file_name}")

    else:
        st.caption("No documents uploaded yet.")

    st.divider()

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()


# Main heading
st.title("SmartDoc AI")

st.write(
    "Upload your PDF documents and ask questions. "
    "SmartDoc AI will find answers from your documents."
)

st.divider()


# Dashboard
col1, col2, col3 = st.columns(3)

with col1:
    status = "Ready" if st.session_state.vector_store else "Not Ready"
    st.metric("Knowledge Base", status)

with col2:
    st.metric(
        "Total Documents",
        len(st.session_state.indexed_files)
    )

with col3:
    st.metric("AI Model", "Ollama")


st.divider()


# PDF upload section
st.subheader("📂 Upload Documents")

uploaded_files = st.file_uploader(
    "Choose your PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


if uploaded_files:

    if st.button("Process PDFs", type="primary"):

        upload_folder = PROJECT_ROOT / "data" / "uploaded"
        upload_folder.mkdir(parents=True, exist_ok=True)

        pdf_paths = []

        for file in uploaded_files:

            file_path = upload_folder / file.name

            with open(file_path, "wb") as f:
                f.write(file.getbuffer())

            pdf_paths.append(file_path)

        try:

            with st.spinner("Processing your documents..."):

                vector_store = build_vector_store(
                    pdf_paths,
                    settings
                )

                st.session_state.vector_store = vector_store

                st.session_state.indexed_files = [
                    file.name for file in uploaded_files
                ]

                st.session_state.chat_history = []

            st.success("Your PDFs have been processed successfully!")

            st.rerun()

        except Exception as error:

            st.error(f"Error processing PDFs: {error}")


st.divider()


# Chat section
st.subheader("💬 Ask Your Documents")

if st.session_state.vector_store is None:

    st.info("Upload and process your PDF documents to start chatting.")

else:

    st.write("Ask any question related to your uploaded documents.")

    # Suggested questions
    st.caption("Suggested Questions")

    suggestions = [
        "What is this document about?",
        "Summarize this PDF.",
        "Explain the main topics."
    ]

    cols = st.columns(3)

    for i, question in enumerate(suggestions):

        if cols[i].button(question, use_container_width=True):
            st.session_state.selected_question = question
            st.rerun()


    # Display previous chat messages
    for chat in st.session_state.chat_history:

        with st.chat_message("user"):
            st.write(chat["question"])

        with st.chat_message("assistant"):
            st.write(chat["answer"])
            show_sources(chat["sources"])


    # Get question from user
    question = st.chat_input("Ask something about your PDFs...")


    # Check if a suggested question was selected
    if st.session_state.selected_question:

        question = st.session_state.selected_question
        st.session_state.selected_question = None


    # Generate answer
    if question:

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Finding the answer..."):

                try:

                    result = answer_question(
                        st.session_state.vector_store,
                        question,
                        settings,
                        provider
                    )

                    answer = result["answer"]
                    sources = result.get("sources", [])

                    st.write(answer)

                    show_sources(sources)

                    # Save conversation
                    st.session_state.chat_history.append({
                        "question": question,
                        "answer": answer,
                        "sources": sources
                    })

                except Exception as error:

                    st.error(f"Error generating answer: {error}")

        st.rerun()


st.divider()


# Project information
with st.expander("ℹ️ How SmartDoc AI Works"):

    st.write("""
    SmartDoc AI is a Retrieval Augmented Generation (RAG)
    based PDF Question Answering application.

    **How it works:**

    1. Upload PDF documents.
    2. Extract text from PDF files.
    3. Split text into smaller chunks.
    4. Generate embeddings using Hugging Face.
    5. Store document embeddings in ChromaDB.
    6. Retrieve relevant information using similarity search.
    7. Filter irrelevant results using relevance scores.
    8. Generate answers using Ollama.

    **Technologies Used:**

    - Python
    - Streamlit
    - LangChain
    - ChromaDB
    - Hugging Face Embeddings
    - Ollama
    """)

