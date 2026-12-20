from langchain_huggingface import HuggingFaceEmbeddings
def create_embeddings(model_name="sentence-transformers/all-MiniLM-L6-v2"):
    # Public model is downloaded once and then run locally; no HF inference API/token.
    return HuggingFaceEmbeddings(model_name=model_name,model_kwargs={"device":"cpu"},encode_kwargs={"normalize_embeddings":True})
