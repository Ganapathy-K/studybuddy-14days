from studybuddy.kb import build_index

QUESTIONS = [
    "What is a token?",
    "Why does my chat get slower with more messages?",
    "How do I keep my API key safe?",
    "How does RAG help an LLM give better answers?",
    "What is chunking in RAG?",
]

store = build_index()
print(len(store.get()["ids"]), "chunks in the vector store")


def show(docs):
    """Print the source, page and start of each chunk, to check it by hand."""
    for doc in docs:
        page = doc.metadata.get("page")
        where = doc.metadata["source"] + (f" page {page + 1}" if page is not None else "")
        print(f"  {where}: {doc.page_content[:90]!r}")


for question in QUESTIONS:
    print("\n" + question)
    show(store.similarity_search(question, k=3))

question = QUESTIONS[4]
print("\nCompare on:", question)
print("k=2")
show(store.similarity_search(question, k=2))
print("k=6")
show(store.similarity_search(question, k=6))
print("MMR, k=6")
show(store.max_marginal_relevance_search(question, k=6))
