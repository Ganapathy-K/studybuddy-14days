# Day 6
- **Challenge:** I told StudyBuddy my name and exam date, asked 2 other questions, then asked for both.
- **Before trimming (last 10 messages):** "Your name is Ganapathy, and your exam is scheduled for 15 January."
- **After trimming (last 4 messages):** "I don't have any personal details about you." It forgot at turn 4, because my first message was trimmed.
- **Project task:** the `chat(history, user_text)` function in `chat.py` returns the reply and the updated history, and keeps the last 10 messages.
- **LLMs are stateless:** every call starts from zero.
- **Chat history:** my code sends the whole list of messages on every turn, so the LLM can use my earlier messages.
- **Cost of history:** turns 1, 2, 3 and 4 send 1, 3, 5 and 7 messages, plus the system message. More messages mean more tokens, slower replies and a fuller context window.
- **Persona:** the system message tells StudyBuddy to be friendly, ask a question after every explanation, and never make up an answer. Trimming never drops it.

## LinkedIn post
https://lnkd.in/p/gQWqFsb7
