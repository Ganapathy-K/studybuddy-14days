# Day 3

## Challenge: same 3 prompts, 3 models
- Groq large: `openai/gpt-oss-120b` (cloud)
- Groq small: `openai/gpt-oss-20b` (cloud)
- Ollama local: `llama3.2` (runs on my PC)

Script: `day03_compare.py`, temperature 0.3. The first call to each model is not timed, so loading time is left out.

Prompts:
1. "What is an AI agent? Answer in 2 lines."
2. "Explain what RAG is in 3 short lines."
3. "What is temperature in an LLM? Answer in 2 lines."

## How I scored (1 to 5)
Start at 5.
- Wrong: score 1, stop.
- Missing part of my answer key: −1.
- Did not keep to the lines asked for: −1.
- Textbook words a beginner would look up: 1–2 words −1, 3 or more −2.

Answer keys:
- AI agent: LLMs that pick and run tools until the job is done.
- RAG: the LLM first fetches the right pages, then answers from them.
- Temperature: 0 means steady, higher means more creative.

## Results

| Model | AI agent | RAG | Temperature | Total (of 15) | Average time |
|---|---|---|---|---|---|
| Groq large (`openai/gpt-oss-120b`) | 2 (0.3s) | 4 (0.6s) | 3 (0.5s) | 9 | 0.47s |
| Groq small (`openai/gpt-oss-20b`) | 3 (0.6s) | 3 (0.5s) | 3 (0.5s) | 9 | 0.53s |
| Ollama local (`llama3.2`) | 2 (3.7s) | 1 (0.3s) | 3 (0.2s) | 6 | 1.4s |

- Hallucination: `llama3.2` said RAG means "Residual Activity Group", a kind of radioactive waste.
- None of the 3 AI agent answers mentioned the LLM or tools.

## Project task
`studybuddy/llm.py`: `get_llm()` reads `LLM_PROVIDER` from `.env`. `ollama` returns `llama3.2` on my PC; anything else returns Groq `openai/gpt-oss-120b`.

## Full answers

**Groq large, AI agent (0.3s)**
An AI agent is a software entity that perceives its environment, makes decisions, and takes actions autonomously.
It uses algorithms—often machine learning—to achieve specific goals or solve problems.

**Groq large, RAG (0.6s)**
- **RAG (Retrieval‑Augmented Generation)** combines a language model with a document retriever.
- The retriever fetches relevant external texts, which the generator then uses to produce more accurate, up‑to‑date answers.
- This hybrid approach improves factuality and domain coverage beyond what the model alone can provide.

**Groq large, temperature (0.5s)**
Temperature is a sampling hyperparameter that scales the logits before soft‑max, controlling the randomness of token selection.
Higher values yield more diverse, creative outputs; lower values make the model’s responses more deterministic.

**Groq small, AI agent (0.6s)**
An AI agent is a software entity that perceives its environment and takes actions to achieve goals.
It uses algorithms such as machine learning to adapt and optimize its behavior over time.

**Groq small, RAG (0.5s)**
**RAG (Retrieval‑Augmented Generation)**
1. It blends a search step with a language model, pulling in relevant documents before answering.
2. The model uses the retrieved text as context to generate more accurate, up‑to‑date responses.
3. It improves factuality and reduces hallucinations compared to pure generation.

**Groq small, temperature (0.5s)**
Temperature is a sampling parameter that scales the logits before softmax, controlling the randomness of the output.
Low values (≈0) make the model deterministic and conservative, while high values (≈1–2) increase diversity and creativity.

**Ollama local, AI agent (3.7s)**
An AI agent is a software program that can perceive its environment, take actions, and learn from its experiences to achieve a specific goal or objective. It is a type of artificial intelligence (AI) system that can interact with and adapt to its surroundings, often using machine learning and other advanced technologies.

**Ollama local, RAG (0.3s)**
RAG (Residual Activity Group) refers to a subset of radioactive waste that remains after the initial treatment and storage phases. RAG is typically highly radioactive and requires specialized storage and disposal facilities. Its removal is a significant challenge due to its intense radiation levels.

**Ollama local, temperature (0.2s)**
In a Large Language Model (LLM), temperature refers to a hyperparameter that controls the output distribution of the model. A lower temperature results in a more focused and specific output, while a higher temperature produces a more diverse and general output.

## What I learned
- **Open models, what I cannot do:** I can't run a big open model on my own PC: gpt-oss-120b is 65 GB, 37.5 times bigger than llama3.2 (3.2B, 2.0 GB).
- **Closed models:** I can only use a closed model like Gemini through the company's API, because the company never shares its weights, the numbers the model learned.
- **Privacy:** on Ollama my question stays on my PC; on Groq it goes to Groq's computers, so an outside company can read it.
- **Cost:** all 3 cost ₹0. Ollama costs me PC space and speed but stays private; Groq costs me privacy.
- **Context window:** it didn't help me pick: all 3 read 131,072 tokens at once.
- **Free limits:** Ollama has no limit. Groq's free tier gives 100 questions a day and 8,000 tokens a minute per model; question 101 gets a rate limit error until it resets.
- **langchain-core:** gives every model the same invoke function, so switching from Groq to Ollama is a one-line change in .env.
- **langchain:** without it, every new model brand needs its own import, if and return line in get_llm; with it, one init_chat_model line covers every brand.
- **langchain-groq, langchain-ollama:** they let me use the same invoke function for both brands in one line.
- **LangGraph:** without it, I'd write the if/else statements and the while loop myself, to pick the next node from each node's output.
- **LangSmith:** without it, I'd only see the final answer, not which step went wrong.
- **Ollama in LangChain:** an Ollama model on my own PC can also pick and run tools (llama3.2 lists "tools" in `ollama show`).
- **Groq models:** 11 models; 4 answer questions, and I picked the biggest, gpt-oss-120b, which reads 131,072 tokens at once.
- **Gemini in LangChain:** ChatGoogleGenerativeAI fits get_llm, because it answers to the same invoke function; Google's own genai.Client doesn't.
- **LangChain overview:** LangChain is for building agents: create_agent joins a model, tools and a prompt, on top of LangGraph, with LangSmith to debug.
- **Starter code:** ran as given: groq 0.4s, local llama3.2 2.0s, on "What is generative AI? Answer in one line."

## LinkedIn post
https://lnkd.in/p/gwTzFNFM
