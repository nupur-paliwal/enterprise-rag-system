import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/query-stream"

st.title("Enterprise RAG Assistant")

user_input = st.chat_input("Ask something...")

if user_input:

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):

        response_placeholder = st.empty()

        full_response = ""

        with requests.post(
            API_URL,
            json={"question": user_input},
            stream=True
        ) as r:

            for chunk in r.iter_content(chunk_size=1024):

                if chunk:
                    text = chunk.decode("utf-8")
                    full_response += text

                    response_placeholder.markdown(full_response + "▌")

        response_placeholder.markdown(full_response)
