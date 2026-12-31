import time

from studybuddy.llm import get_llm
from studybuddy.rag import name_source, rag_chain, retriever

IN_NOTES = [
    "What is a token?",
    "Why does my chat get slower with more messages?",
    "How do I keep my API key safe?",
    "How does RAG help an LLM give better answers?",
    "What is chunking in RAG?",
]
NOT_IN_NOTES = ["What is overfitting?", "Who won the 2026 FIFA World Cup?"]

for question in IN_NOTES + NOT_IN_NOTES:
    print("\n" + question)
    print("Chunks:", [name_source(doc) for doc in retriever.invoke(question)])
    print(rag_chain.invoke(question))
    time.sleep(20)  # Groq allows 8,000 tokens a minute, about 3 questions

# Closed-book: the LLM answers from memory. Open-book: it reads my notes first.
question = "How many messages does my StudyBuddy chat send on turn 4?"
print("\n" + question)
print("Closed-book:", get_llm().invoke(question).content)
print("Open-book:", rag_chain.invoke(question))
