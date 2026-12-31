import streamlit as st

from studybuddy.chains import make_flashcards, study_chain, summarise_docs
from studybuddy.chat import chat
from studybuddy.loaders import load_all
from studybuddy.rag import name_source, rag_chain, retriever

st.title("StudyBuddy")
if "history" not in st.session_state:
    st.session_state.history = []
if "points" not in st.session_state:
    st.session_state.points = ""
if "cards" not in st.session_state:
    st.session_state.cards = []
if "summary" not in st.session_state:
    st.session_state.summary = ""
if "notes" not in st.session_state:
    st.session_state.notes = None

mode = st.sidebar.radio("Mode", ["Chat", "Ask my notes"])
topic = st.sidebar.text_input("Topic")
if st.sidebar.button("Explain"):
    st.session_state.points = study_chain.invoke({"topic": topic, "level": "beginner"})
st.write(st.session_state.points)
if st.sidebar.button("Flashcards"):
    st.session_state.cards = make_flashcards(topic).cards
for card in st.session_state.cards:
    st.expander(card.question).write(card.answer)
if st.sidebar.button("Summarise my notes"):
    st.session_state.summary = summarise_docs(load_all("data"))
st.write(st.session_state.summary)

if prompt := st.chat_input("Ask me anything you are studying"):
    if mode == "Ask my notes":
        st.session_state.notes = (prompt, rag_chain.invoke(prompt), retriever.invoke(prompt))
    else:
        _, st.session_state.history = chat(st.session_state.history, prompt)

if mode == "Chat":
    for message in st.session_state.history:
        st.chat_message(message.type).write(message.content)
elif st.session_state.notes:
    question, answer, docs = st.session_state.notes
    st.chat_message("human").write(question)
    st.chat_message("ai").write(answer)
    with st.expander("Sources: the chunks the LLM read"):
        for doc in docs:
            st.markdown(f"**{name_source(doc)}**")
            st.text(doc.page_content)
