from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature=0.3):
    """Return the Groq chat model, to set up the model in one place."""
    return ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)
