# Day 5
- **Challenge:** 5 flashcards and a 3-question quiz on the context window of an LLM. My score: 3 of 3.
- **Project task:** 4 Pydantic models in `schemas.py`, 2 functions in `chains.py`.
- **LLM's mistake:** it marked only "2048 tokens" as fitting a 2048-token context window. "500 tokens" fits too.
- **Free text vs fields:** in free text, my code can't hide the correct answer. With fields, it can.
- **`with_structured_output()`:** the LLM fills in my Pydantic model.
- **Check the result:** a field can still hold a wrong value, so my code checks that `correct_index` is 0 to 3.
- **Everyday uses:** pull a name out of an email, mark an email as a complaint or a question, make a quiz.

## LinkedIn post
https://lnkd.in/p/giMm2AcF
