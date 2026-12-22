import streamlit as st
import ollama
import fitz
import os

def extract_text_from_pdf(uploaded_file):
    doc = fitz.open(uploaded_file)
    text = ""
    for page in doc
        text += page.get_text()
    return text

def save_uploaded_file(uploaded_file):
    save_path = os.getcwd()
    file_path = os.path.join(save_path, uploaded_file.name)

    with open(file_path, "wb")  as f:
        f.write(uploaded_file.getbuffer())

    return st.success(f"Saved file: {uploaded_file.name} to {save_path}")

 
st.title("Chat with PDF")
uploaded_file = st.file_uploader("Upload your PDF file", type="pdf")