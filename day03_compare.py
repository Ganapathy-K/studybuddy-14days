import time

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

models = {
    "Groq large (openai/gpt-oss-120b)": ChatGroq(model="openai/gpt-oss-120b", temperature=0.3),
    "Groq small (openai/gpt-oss-20b)": ChatGroq(model="openai/gpt-oss-20b", temperature=0.3),
    "Ollama local (llama3.2)": ChatOllama(model="llama3.2", temperature=0.3),
}
prompts = [
    "What is an AI agent? Answer in 2 lines.",
    "Explain what RAG is in 3 short lines.",
    "What is temperature in an LLM? Answer in 2 lines.",
]

for name, model in models.items():
    model.invoke("Hi")  # first call loads the model, so it is not timed
    for prompt in prompts:
        start = time.time()
        answer = model.invoke(prompt).content
        print(f"--- {name} | {prompt} | {time.time() - start:.1f}s ---\n{answer}\n")
