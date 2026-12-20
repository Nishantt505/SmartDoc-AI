
from pathlib import Path
from langchain_chroma import Chroma


def create_vector_store(
    documents,
    embeddings,
    persist_directory,
    collection_name
):

    path = Path(persist_directory)
    path.mkdir(parents=True, exist_ok=True)

    # Connect to the existing ChromaDB collection
    vector_store = Chroma(
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory=str(path),
        collection_metadata={"hnsw:space": "cosine"}
    )

    # Remove old document chunks before adding new ones
    existing_data = vector_store.get()

    if existing_data["ids"]:
        vector_store.delete(ids=existing_data["ids"])

    # Add newly uploaded document chunks
    vector_store.add_documents(documents)

    return vector_store
