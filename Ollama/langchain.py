import streamlit as st
from langchain_community.llms import Ollama

st.title("Local LLM with Langchain!")

prompt = st.text_area(label="Write your prompt.")
button = st.button("Okay")

if button:
    if prompt:
        llm = Ollama(model="llama3.1")

        with st.spinner("Generating response..."):
            response = llm.invoke(prompt)

        st.markdown(response)
    else:
        st.warning("Please enter a prompt.")