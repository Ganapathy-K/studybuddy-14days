# Day 10
- **Challenge, five questions:** I stored 37 chunks in Chroma, asked 5 questions, and checked the top 3 chunks for each one by hand. The right chunk came back for 4 of 5.

| Question | Did the right chunk come back? | Where it was |
|---|---|---|
| What is a token? | Yes, 1st | my_notes.txt |
| Why does my chat get slower with more messages? | Yes, 1st | my_notes.txt |
| How do I keep my API key safe? | Yes, 1st | my_notes.txt |
| How does RAG help an LLM give better answers? | Yes, 2nd | wikipedia_rag.pdf, page 1 |
| What is chunking in RAG? | No, it was 5th | wikipedia_rag.pdf, page 4 |

- **k=2 or k=6:** for "What is chunking in RAG?", k=2 missed the right chunk and k=6 found it.
- **Normal search or MMR:** for the same question with k=6, normal search found the right chunk and MMR didn't. MMR picked chunks that were different from each other, but some were off topic, like my notes on rate limits.
- **Project task:** `studybuddy/kb.py` now has `build_index()` and `get_retriever()`. I ran it twice, and the store still had 37 chunks, so there were no duplicates.

## LinkedIn post
https://lnkd.in/p/gQa2te-M
