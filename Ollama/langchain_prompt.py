import streamlit as st
from langchain_community.llms import Ollama
from langchain_classic.chains import LLMChain
from langchain_core.prompts import PromptTemplate

st.title("Local LLM with LangChain")

prompt = st.text_area(label="Write your prompt")
button = st.button("Okay")

if button:
    if prompt:
        llm = Ollama(model='llama3.1')

        template = """You are a helpful assistant. You have been asked the following question 
        
        Question : {question}

        Please provide a detailed and thoughtful response as a list with short item.
        """

        prompt_template = PromptTemplate(template=template, input_variables=["question"])

        chain = LLMChain(llm = llm, prompt=prompt_template)

        st.spinner("Generating response...")
        response = chain.run(prompt)

        st.markdown(response)
