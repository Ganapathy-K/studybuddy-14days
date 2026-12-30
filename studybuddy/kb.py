from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from studybuddy.loaders import load_all


def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    """Return the documents cut into chunks, to search small pieces."""
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(docs)


def get_embeddings():
    """Return the embedding model, to turn each chunk into numbers that hold its meaning."""
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


def build_index(folder="data"):
    """Return the vector store, filled only when it is empty, to avoid duplicate chunks."""
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory="./chroma_db",
    )
    if not store.get(limit=1)["ids"]:
        store.add_documents(split_docs(load_all(folder)))
    return store


def get_retriever(k=4, search_type="similarity"):
    """Return a retriever, to get the k best chunks for a question."""
    return build_index().as_retriever(search_type=search_type, search_kwargs={"k": k})
