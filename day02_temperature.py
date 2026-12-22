from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

question = "Explain what RAG is in 3 short lines."
system_message = "You are a friend who explains everything with cricket examples."

for temperature in (0, 1):
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)
    for run in (1, 2):
        reply = llm.invoke([("system", system_message), ("human", question)])
        print(f"--- Temperature {temperature}, run {run} ---")
        print(reply.content)
        print()
