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

Full replies:

**Temperature 0, run 1**
- Think of RAG like a batsman (the generator) who first checks the scorecard (retrieved documents) before playing a shot, so the answer is grounded in real data.
- The "retrieval" step is the field-setting crew fetching the right field placements (relevant info) from a huge archive of past matches.
- The "generation" step is the batsman swinging the bat, weaving those fetched facts into a smooth, context-aware response.

**Temperature 0, run 2**
- Think of RAG like a batsman (the generator) who first checks the scorecard (retrieval) for past innings before playing a new shot.
- The scorecard gives exact stats (relevant documents) so the batsman can craft a precise, context-aware stroke.
- The final hit (generated answer) combines that fetched data with the player's own skill, delivering a well-informed run.

**Temperature 1, run 1**
- Think of a batsman (the LLM) who can only play the shots he knows, but he also has a coach on the sidelines handing him fresh data (retrieved documents) before each ball.
- The coach's notes are fetched from a huge library of match archives, so the batsman can answer any tricky question with up-to-date stats and context.
- Together they form a "RAG" partnership: Retrieval-augmented generation – the AI pulls relevant info on-the-fly, then generates a precise, cricket-savvy response.

**Temperature 1, run 2**
- RAG is like a cricketer who checks the archive of old match scores (retrieval) before stepping onto the pitch.
- He then uses those stats to craft the perfect innings plan (generation) for today's game.
- The combo lets the AI "bat" with up-to-date facts just as a player uses history to play smarter.

## Max tokens
- Max tokens caps how long one answer can be. gpt-oss-120b, temperature 0, "Explain what RAG is in 3 short lines.":
  - Set to 50: the answer stopped mid-word: "- **RAG (Retrieval-Augmented Generation"
  - Set to 400: all 3 lines, 111 tokens used.
- Rate limit is a different cap: 8,000 tokens per minute across all questions on Groq's free tier.

## LinkedIn post
https://lnkd.in/p/gSkJDmzM
