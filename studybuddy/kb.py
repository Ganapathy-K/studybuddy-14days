from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    """Return the documents cut into chunks, to search small pieces."""
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(docs)


def get_embeddings():
    """Return the embedding model, to turn each chunk into numbers that hold its meaning."""
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
