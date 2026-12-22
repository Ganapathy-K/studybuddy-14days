from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)

question = "Explain what RAG is in 3 short lines."
system_messages = {
    "Patient teacher": "You are a patient teacher for absolute beginners.",
    "Strict examiner": "You are a strict examiner.",
    "Cricket friend": "You are a friend who explains everything with cricket examples.",
}

for name, system_message in system_messages.items():
    reply = llm.invoke([("system", system_message), ("human", question)])
    print(f"--- {name} ---")
    print(reply.content)
    print()
