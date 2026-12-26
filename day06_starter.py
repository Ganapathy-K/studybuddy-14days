from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()
history = [SystemMessage("You are StudyBuddy, a friendly study helper for beginners.")]

while True:
    text = input("You: ")
    if text.lower() in {"quit", "exit"}:
        break
    history.append(HumanMessage(text))
    reply = llm.invoke(history)
    history.append(reply)                  # the AI reply goes back into history
    history = [history[0]] + history[-4:]  # keep the system message + last 4 messages
    print("StudyBuddy:", reply.content)
