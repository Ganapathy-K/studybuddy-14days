import streamlit as st
from studybuddy.llm import get_llm

SYSTEM = {"role": "system", "content": "You are StudyBuddy, a friendly study helper."}

st.title("StudyBuddy")
if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Ask me anything you are studying"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    reply = get_llm().invoke([SYSTEM] + st.session_state.messages).content
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
