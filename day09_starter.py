from itertools import combinations

import numpy as np

from studybuddy.kb import get_embeddings, split_docs
from studybuddy.loaders import load_all

docs = load_all("data")
print(len(docs), "documents")

# Overlap = 20% of the chunk size (200 for 1000)
for size in [300, 1000, 2000]:
    total = cuts = mid_sentence = 0
    for doc in docs:
        chunks = split_docs([doc], chunk_size=size, chunk_overlap=size // 5)
        total += len(chunks)
        # The last chunk ends where the document ends, so it is not a cut
        for chunk in chunks[:-1]:
            cuts += 1
            mid_sentence += not chunk.page_content.rstrip().endswith((".", "!", "?"))
    print(f"Chunk size {size}: {total} chunks, {mid_sentence} of {cuts} cuts are not at the end of a sentence")

sentences = [
    "RAG finds the right passage before the LLM answers.",
    "The LLM reads matching text from my notes, then replies.",
    "Retrieval gives a language model facts it was not trained on.",
    "Haaland scored two goals.",
    "The striker found the net twice.",
    "Tomato soup tastes better with black pepper.",
]


def cosine(x, y):
    """Return the cosine similarity of two embeddings, to compare their meaning."""
    return np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y))


vectors = get_embeddings().embed_documents(sentences)
print(len(vectors[0]), "numbers in each embedding")
for i, sentence in enumerate(sentences, start=1):
    print(i, sentence)
scores = [(cosine(vectors[i], vectors[j]), i + 1, j + 1) for i, j in combinations(range(6), 2)]
for score, i, j in sorted(scores, reverse=True):
    print(f"{i} and {j}: {score:.3f}")
