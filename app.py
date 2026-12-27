import streamlit as st

from studybuddy.chains import make_flashcards, study_chain
from studybuddy.chat import chat

st.title("StudyBuddy")
if "history" not in st.session_state:
    st.session_state.history = []
if "points" not in st.session_state:
    st.session_state.points = ""
if "cards" not in st.session_state:
    st.session_state.cards = []

topic = st.sidebar.text_input("Topic")
if st.sidebar.button("Explain"):
    st.session_state.points = study_chain.invoke({"topic": topic, "level": "beginner"})
st.write(st.session_state.points)
if st.sidebar.button("Flashcards"):
    st.session_state.cards = make_flashcards(topic).cards
for card in st.session_state.cards:
    st.expander(card.question).write(card.answer)

if prompt := st.chat_input("Ask me anything you are studying"):
    _, st.session_state.history = chat(st.session_state.history, prompt)

for message in st.session_state.history:
    st.chat_message(message.type).write(message.content)
