
# SmartDoc AI – RAG-Based PDF Question Answering Chatbot

SmartDoc AI is a PDF question-answering chatbot built using Retrieval Augmented Generation (RAG).

It allows users to upload PDF documents and ask questions based on their content. The application retrieves relevant information from uploaded documents and generates answers using a locally running LLM.

## Features

- Upload and process PDF documents.
- Ask questions about uploaded documents.
- Retrieve relevant text using semantic search.
- Generate answers using a local Ollama LLM.
- Display source PDF names and page numbers.
- Avoid unsupported answers when information is not available.
- No paid API key or subscription required.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| LangChain | RAG workflow |
| ChromaDB | Vector database |
| Hugging Face | Local text embeddings |
| Sentence Transformers | Embedding model |
| Ollama | Local LLM |
| PyPDF | PDF text extraction |

## Project Architecture

1. PDF Upload – Users upload PDF documents.
2. Text Extraction – Text is extracted from PDFs.
3. Text Chunking – Documents are divided into smaller chunks.
4. Embeddings – Text chunks are converted into vector embeddings.
5. Vector Storage – Embeddings are stored in ChromaDB.
6. Retrieval – Relevant chunks are retrieved for a question.
7. Answer Generation – Ollama generates an answer using the retrieved context.
8. Source Display – The application displays the source document and page number.

## Project Structure

```text
SmartDoc-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── setup.bat
├── run.bat
├── verify_setup.py
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── llm.py
│   └── rag_pipeline.py
│
├── data/
│   ├── sample_documents/
│   └── uploaded/
│
└── screenshots/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SmartDoc-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running before starting the application.

### 5. Configure environment variables

Copy `.env.example` to `.env` and check the local configuration.

### 6. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## Sample Questions

- What is Python?
- Why is Python used in Data Science?
- What are the applications of Python?
- What is Generative AI?

The answers depend on the content of the uploaded PDF documents.

## Testing

The application was tested with the following scenarios:

- Questions answered using uploaded PDF content.
- Relevant source PDF and page number displayed.
- Questions about information absent from the documents returned a not-found response.

## Privacy and Cost

- The LLM runs locally through Ollama.
- Embeddings are generated locally using Sentence Transformers.
- No paid API key is required.
- Uploaded documents and the local vector database are stored on the user's machine.

Note: The embedding model may need to be downloaded the first time it is used.

## Future Improvements

- Support for more document formats.
- Better document management.
- Improved retrieval and answer quality.
- Conversation export.
- More evaluation tests.

## Author

**Nishant Singh Kushwah**

B.Tech Graduate | Computer Science and Engineering (Data Science)

Developed SmartDoc AI as a hands-on project to explore Generative AI, Retrieval-Augmented Generation (RAG), and document-based question answering using open-source technologies.
