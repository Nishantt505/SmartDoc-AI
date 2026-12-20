
from src.document_loader import load_pdf
from src.text_splitter import split_documents
from src.embeddings import create_embeddings
from src.vector_store import create_vector_store
from src.llm import get_chat_model, generate_answer


RELEVANCE_THRESHOLD = 0.20

NOT_FOUND_MESSAGE = (
    "I could not find that information in the uploaded documents."
)


def build_vector_store(pdf_paths, settings):

    if not pdf_paths:
        raise ValueError("Upload at least one PDF")

    pages = []

    for path in pdf_paths:
        pages.extend(load_pdf(path))

    chunks = split_documents(
        pages,
        settings.chunk_size,
        settings.chunk_overlap
    )

    if not chunks:
        raise ValueError("No text chunks could be created")

    embeddings = create_embeddings(settings.embedding_model)

    return create_vector_store(
        chunks,
        embeddings,
        settings.persist_directory,
        settings.collection_name
    )


def is_summary_question(question):

    question = question.lower().strip()

    summary_words = [
        "summarize",
        "summary",
        "summarise",
        "overview",
        "main topics",
        "main points",
        "key points",
        "what is this document about",
        "what does this document contain",
        "explain the document",
        "describe this document"
    ]

    return any(word in question for word in summary_words)


def get_document_context(vector_store):

    # Get all stored document chunks
    data = vector_store.get(
        include=["documents", "metadatas"]
    )

    documents = data.get("documents") or []
    metadatas = data.get("metadatas") or []

    if not documents:
        return "", []

    context_parts = []
    sources = []
    seen = set()

    for content, metadata in zip(documents, metadatas):

        if not content:
            continue

        metadata = metadata or {}

        file_name = metadata.get("source", "Unknown PDF")
        page_number = metadata.get("page", "Unknown")

        context_parts.append(
            f"Source: {file_name}, Page: {page_number}\n"
            f"Content:\n{content}"
        )

        source_key = (file_name, page_number)

        if source_key not in seen:
            sources.append({
                "file": file_name,
                "page": page_number
            })
            seen.add(source_key)

    context = "\n\n---\n\n".join(context_parts)

    return context, sources


def answer_question(vector_store, question, settings, provider=None):

    if not question.strip():
        raise ValueError("Enter a question")

    # For summary questions, retrieve the complete document
    if is_summary_question(question):

        context, sources = get_document_context(vector_store)

        if not context:
            return {
                "answer": NOT_FOUND_MESSAGE,
                "sources": []
            }

    else:

        # For normal questions, retrieve relevant chunks
        results = vector_store.similarity_search_with_relevance_scores(
            question,
            k=settings.retrieval_k
        )

        matches = [
            (doc, score)
            for doc, score in results
            if score >= RELEVANCE_THRESHOLD
        ]

        if not matches:
            return {
                "answer": NOT_FOUND_MESSAGE,
                "sources": []
            }

        context_parts = []
        sources = []
        seen = set()

        for doc, score in matches:

            file_name = doc.metadata.get("source", "Unknown PDF")
            page_number = doc.metadata.get("page", "Unknown")

            context_parts.append(
                f"Source: {file_name}, Page: {page_number}\n"
                f"Content:\n{doc.page_content}"
            )

            source_key = (file_name, page_number)

            if source_key not in seen:
                sources.append({
                    "file": file_name,
                    "page": page_number
                })
                seen.add(source_key)

        context = "\n\n---\n\n".join(context_parts)

    # Generate the final answer using local Ollama
    model = get_chat_model(settings, provider)

    answer = generate_answer(
        model,
        question,
        context
    )

    return {
        "answer": answer,
        "sources": sources
    }
