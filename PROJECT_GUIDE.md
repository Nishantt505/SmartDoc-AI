# SmartDoc AI – Project Guide

## Generative AI and LLMs
Generative AI creates content. A large language model (LLM) is trained on text and can generate language, but it does not automatically know the contents of a PDF uploaded to this app.

## RAG
Retrieval-Augmented Generation combines retrieval and generation. First, the system searches for relevant document passages. Then it gives those passages and the question to an LLM to generate a grounded answer.

## Embeddings and semantic search
An embedding is a numeric vector representing text. An embedding model maps text into a vector space; semantic search compares vectors to find passages with related meaning. This project uses `all-MiniLM-L6-v2` locally.

## LangChain and ChromaDB
LangChain provides reusable components for documents, splitting, prompts and model integrations. ChromaDB stores vectors, text and metadata locally and performs similarity search. This project configures cosine distance.

## File responsibilities
- `app.py`: Streamlit UI and upload/question interactions.
- `src/config.py`: project settings and environment variables.
- `src/document_loader.py`: extracts PDF text page-by-page.
- `src/text_splitter.py`: creates overlapping chunks.
- `src/embeddings.py`: loads the local embedding model.
- `src/vector_store.py`: creates the local Chroma collection.
- `src/llm.py`: initializes the local Ollama model and builds the grounded prompt.
- `src/rag_pipeline.py`: connects loading, splitting, indexing, retrieval and generation.
- `verify_setup.py`: checks Python, imports and sample PDFs.

## Limitations
Scanned PDFs need OCR. RAG can retrieve irrelevant passages or miss useful ones; always verify important answers. Local model speed depends on hardware.
