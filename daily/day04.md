# Day 4

## Workflow vs agent
In a workflow, I decide the steps. In an agent, the LLM decides the steps.

## Challenge: 2 chains
- `explain_chain`: explains a topic at a chosen level.
- `study_chain`: explains a topic, then turns the explanation into 3 revision points.

Script: `day04_starter.py`. `study_chain` ran on 3 topics with `.batch()`, at college level.

## Project task
`studybuddy/chains.py`: holds both chains, with the system prompt text inside the prompt template.

## Revision points from `study_chain`

**Temperature of an LLM, school level (final prompt: simple words, at most 12 words per point)**
- Temperature sets how creative or predictable the model’s text is.
- Low temperature = safe, clear, repeats common wording.
- High temperature = random, surprising, imaginative, gives varied responses.

First run, college level (first prompt):

**Tokens**
- **Token = basic unit** – a word, sub‑word piece, punctuation, or single character that the model reads.
- **Tokenization** – the input sentence is split into tokens using a fixed vocabulary, then each token is turned into a numeric ID for the model.
- **Why sub‑words?** – they let a limited vocabulary cover rare or new words by breaking them into common pieces, enabling efficient handling and generation.

**Temperature of an LLM**
- **Low temperature (≈0‑0.3):** Sharpened logits → model picks the highest‑probability token → safe, repetitive, factual output.
- **Medium temperature (≈0.5‑0.8):** Moderately flattened distribution → occasional lower‑probability words → balanced variety and coherence.
- **High temperature (≥1.0):** Highly flattened logits → freer sampling → creative, surprising (or nonsensical) text.

**Context window**
- **What it is:** A context window is the chunk of text (measured in tokens) a language model can “see” at once—typically 2 K – 128 K tokens.
- **How it works & why it matters:** The model encodes everything inside the window to predict the next token; anything outside is ignored, so exceeding the window truncates earlier information and can break continuity.
- **Practical tip:** Keep prompts concise—include only essential prior text or use summaries/retrieval‑augmented methods to stay within the window.

## What I learned
- **Prompt template:** a prompt with a gap in it, such as `{topic}`. The student gives the topic, and my prompt template decides how the LLM answers.
- **LCEL (LangChain Expression Language):** in `prompt | model | parser`, each `|` hands the result on its left to the step on its right.
- **Output parser:** the LLM's answer comes with extra details, like the model name and the number of tokens used. `StrOutputParser` keeps only the text.
- **Batch:** `.invoke()` runs 1 topic; `.batch()` runs many topics at the same time.
- **Clear topic:** with the topic `temperature`, the LLM explained physics. With `temperature of an LLM`, it explained the LLM setting.

## LinkedIn post
https://lnkd.in/p/gu_gkkVE
