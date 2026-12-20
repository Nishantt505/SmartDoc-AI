
from dataclasses import dataclass
from pathlib import Path
import os

PROJECT_ROOT = Path(__file__).resolve().parents[1]


@dataclass
class Settings:
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"

    persist_directory: str = str(PROJECT_ROOT / "chroma_db")
    collection_name: str = "smartdoc_documents"

    chunk_size: int = 900
    chunk_overlap: int = 150
    retrieval_k: int = 4

    llm_provider: str = "ollama"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2:3b"


def get_settings():
    return Settings(
        embedding_model=os.getenv(
            "EMBEDDING_MODEL",
            "sentence-transformers/all-MiniLM-L6-v2"
        ),

        persist_directory=os.getenv(
            "CHROMA_PERSIST_DIRECTORY",
            str(PROJECT_ROOT / "chroma_db")
        ),

        collection_name=os.getenv(
            "CHROMA_COLLECTION_NAME",
            "smartdoc_documents"
        ),

        chunk_size=int(os.getenv("CHUNK_SIZE", "900")),
        chunk_overlap=int(os.getenv("CHUNK_OVERLAP", "150")),
        retrieval_k=int(os.getenv("RETRIEVAL_K", "4")),

        llm_provider="ollama",

        ollama_base_url=os.getenv(
            "OLLAMA_BASE_URL",
            "http://localhost:11434"
        ),

        ollama_model=os.getenv(
            "OLLAMA_MODEL",
            "llama3.2:3b"
        )
    )
