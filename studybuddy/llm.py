import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature=0.3):
    """Return the chat model named by LLM_PROVIDER in .env, to switch models in one place."""
    if os.getenv("LLM_PROVIDER", "groq") == "ollama":
        return ChatOllama(model="llama3.2", temperature=temperature)
    return ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)
