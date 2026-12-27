import streamlit as st

from studybuddy.chains import make_flashcards, study_chain
from studybuddy.chat import chat

st.title("StudyBuddy")
if "history" not in st.session_state:
    st.session_state.history = []

topic = st.sidebar.text_input("Topic")
if st.sidebar.button("Explain"):
    st.write(study_chain.invoke({"topic": topic, "level": "beginner"}))
if st.sidebar.button("Flashcards"):
    for card in make_flashcards(topic).cards:
        st.expander(card.question).write(card.answer)

if prompt := st.chat_input("Ask me anything you are studying"):
    _, st.session_state.history = chat(st.session_state.history, prompt)

for message in st.session_state.history:
    st.chat_message(message.type).write(message.content)
