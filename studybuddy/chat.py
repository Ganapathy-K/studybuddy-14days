from langchain_core.messages import HumanMessage, SystemMessage

from studybuddy.llm import get_llm

llm = get_llm()

PERSONA = """You are StudyBuddy, a friendly study helper for beginners.
Encourage the learner.
End every explanation with one question that checks their understanding.
Never give the quiz answer before the learner tries.
Never make up an answer. Say "I am not sure" instead."""


def chat(history, user_text):
    """Return the reply and the updated history, to remember the conversation."""
    history = history + [HumanMessage(user_text)]
    reply = llm.invoke([SystemMessage(PERSONA)] + history)
    history = (history + [reply])[-10:]  # keep the last 10 messages
    return reply.content, history
