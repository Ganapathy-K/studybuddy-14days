# Day 1

## AI vs ML vs DL vs GenAI
![AI vs ML vs DL vs GenAI](images/day01_circles.png)

- AI: the computer follows rules people wrote. Spell check, FIFA AI players (by difficulty level).
- ML: the computer learns rules from past data. Uber fare, Swiggy delivery time.
- DL: the computer learns from raw pictures, sound or text. Shazam, Google Lens.
- GenAI: the computer writes something new. Meta AI on WhatsApp, Google AI Overview.

## Hallucination
- Asked Claude, with no web search: "How much has Avengers: Doomsday made at the box office so far?" Claude said it did not know. Its training data ends October 2026, and the film came out 18 Dec 2026.
- The autocomplete in my code editor suggested "$2.3 billion worldwide per Google". Google shows about $975 million (opening weekend, 21 Dec 2026). That was the hallucination: a made-up number with a made-up source.

## LinkedIn post
https://lnkd.in/p/dPCecSwa

## What I learned
- **Tokens and the context window:** a token is a word or part of a word; the context window is the most tokens the LLM can read at once (131,072 for gpt-oss-120b). "Explain what RAG is in 3 short lines." = 8 words → 11 tokens; "rag" is 1 token, "RAG" is 2 (R + AG).
- **Short history:** GPT-2 (2019) and GPT-3 (2020) only predicted the next token; ChatGPT (2022) added instruction tuning and RLHF, so it could chat. Today: closed (GPT, Gemini, Claude) and open (Llama, Gemma, Mistral, gpt-oss).
