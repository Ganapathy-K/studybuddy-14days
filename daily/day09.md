# Day 9
- **Challenge, chunk sizes:** I split 9 documents (8 PDF pages and 1 text file) with 3 chunk sizes.

| Chunk size | Overlap | Chunks | Cuts not at the end of a sentence |
|---|---|---|---|
| 300 | 60 | 111 | 64 of 102 |
| 1000 | 200 | 37 | 17 of 28 |
| 2000 | 400 | 20 | 8 of 11 |

- **My chunk size:** 1000, with an overlap of 200. 300 cut the most sentences in half, and 2000 brings more text the question didn't ask about.
- **Challenge, cosine similarity:** I compared 6 sentences, 3 about RAG and 3 about something else. Every RAG pair scored higher (0.180 to 0.459) than any RAG sentence paired with an unrelated one (0.133 at most).
- **Surprising pair:** "RAG finds the right passage before the LLM answers." and "Retrieval gives a language model facts it was not trained on." are both about RAG, but scored only 0.180.
- **Project task:** `studybuddy/kb.py` now has `split_docs(docs)` and `get_embeddings()`.

## LinkedIn post
https://lnkd.in/p/gs3rQruz
