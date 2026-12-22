import streamlit as st
import ollama as olma

st.title("Ollama!")
prompt = st.text_area(label="Write your prompt.")
if st.button("Okay"):
    if prompt:
        response = olma.generate(model="llama3.1", prompt=prompt)
        st.markdown(response["response"])
