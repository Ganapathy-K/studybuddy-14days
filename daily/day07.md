# Day 7
- **Challenge:** my web app has a chat box, and a sidebar with "Explain" and "Flashcards" buttons.
- **What broke:** I clicked "Flashcards", and the 3 "Explain" points disappeared.
- **The fix:** `st.session_state`, the app's temporary memory, now keeps the chat, the points and the cards.
- **Project task:** I added `streamlit` to `requirements.txt`, put a screenshot in the README and tagged the commit `v0.1`.
- **Practice:** I told the starter app my name, and it remembered it.
- **Streamlit:** it turns plain Python into a web app, and runs the whole file again on every click.
- **Chat elements:** `st.chat_input` takes my question, and `st.chat_message` shows the reply.
- **API key:** it stays in the `.env` file, never on GitHub.

## LinkedIn post
https://lnkd.in/p/gV2epKjt
