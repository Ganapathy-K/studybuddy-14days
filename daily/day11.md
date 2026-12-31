# Day 11
- **Challenge, seven questions:** I built `rag_chain` and asked 5 questions my notes answer and 2 they don't. All 5 answers named the right source, and both of the others got "I don't know from these notes."

| Question | Source it named |
|---|---|
| What is a token? | my_notes.txt |
| Why does my chat get slower with more messages? | my_notes.txt |
| How do I keep my API key safe? | my_notes.txt |
| How does RAG help an LLM give better answers? | wikipedia_rag.pdf, page 1 |
| What is chunking in RAG? | wikipedia_rag.pdf, page 4 |
| What is overfitting? | I don't know from these notes. |
| Who won the 2026 FIFA World Cup? | I don't know from these notes. |

A text file has no pages, so `my_notes.txt` has no page number.

- **What I changed:** at first, some answers didn't name the file, and "I don't know" still came with sources. I made the prompt stricter and set the temperature to 0. I also changed k from 4 to 6, because the right chunk for "What is chunking in RAG?" is 5th.
- **Closed-book or open-book:** I asked "How many messages does my StudyBuddy chat send on turn 4?" The LLM alone couldn't answer. With my notes, it said 7.
- **Project task:** `studybuddy/rag.py` has `rag_chain`, and the app has an "Ask my notes" mode that shows the answer, with the sources in an expander. This is StudyBuddy v0.2.

## LinkedIn post
https://lnkd.in/p/gTHGphKi
