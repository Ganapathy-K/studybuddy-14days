# Day 2

## Setup
- Virtual environment `.venv`, packages in `requirements.txt`.
- Groq key in `.env`, which stays off GitHub. `.env.example` shows the key name only.
- `studybuddy/llm.py`: `get_llm()` returns the chat model.

## First LLM call
- The starter model `llama-3.3-70b-versatile` gave a 404: it is not one of the models my key can use. Switched to `openai/gpt-oss-120b`.
- First reply (patient teacher, "Explain what an LLM is in 3 short lines."):
  - An LLM (Large Language Model) is a computer program that has read lots of text.
  - It learns patterns in language, so it can predict and generate words like a human writer.
  - You can talk to it, ask questions, or have it help with writing, and it responds based on what it learned.

## Same question, 3 system messages
Human message: "Explain what RAG is in 3 short lines."
- Patient teacher: simple words, key terms in bold.
- Strict examiner: no bullets, technical words ("vector-based document retriever").
- Cricket friend (funniest): "RAG is like a batsman who checks the score-card (retrieves past data) before taking a swing."

## Temperature 0 vs 1 (cricket friend, 2 runs each)
- Temperature 0: both runs opened the same ("a batsman who first checks the scorecard"). The later lines changed.
- Temperature 1: a new picture each run (a coach on the sidelines, then an archive of old match scores).
