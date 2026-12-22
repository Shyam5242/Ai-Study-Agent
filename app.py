import asyncio

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from agent import ask
from notes import add_pdf

st.title("AI study agent")
history = st.session_state.setdefault("history", [])

with st.sidebar:
    for pdf in st.file_uploader("Add your notes (PDF)", type="pdf", accept_multiple_files=True):
        count = add_pdf(pdf, pdf.name)
        st.caption(f"{pdf.name}: {count} chunks" if count else f"{pdf.name}: no readable text")

for m in history:
    if m.type in ("human", "ai") and m.text:
        st.chat_message(m.type).write(str(m.text))

if question := st.chat_input("Ask, or say 'quiz me on...'"):
    st.chat_message("human").write(question)
    try:
        with st.spinner("Thinking"):
            st.session_state.history = asyncio.run(ask(history + [("human", question)]))
        st.rerun()
    except Exception as error:
        st.error(f"Request failed. Check your API key and quota. Details: {error}")
