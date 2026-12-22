import streamlit as st
from langchain_community.llms import Ollama
from langchain_classic.chains import LLMChain
from langchain_core.prompts import PromptTemplate

st.title("Local LLM with Langchain!")

user_name = st.text_input(label="Your Name:")
topic = st.text_input(label="Topic")
question = st.text_input(label="Question:")
instructions = st.text_input(label="Instructions:")
button = st.button("Okay")

if button:
    if user_name and topic and question and instructions:
        llm = Ollama(model='llama3.1')  
        template = """You are a helpful assistant. {name} has asked a question about {topic}.
        
        Question: {question}

        Additional Instructions: {instructions}

        Please provide a detailed and thoughtful response.
        """

        prompt_template = PromptTemplate(template=template, input_variables=["name", "topic", "question", "instructions"])

        chain = LLMChain(llm= llm, prompt=prompt_template)

        response = chain.run({
            "name": user_name,
            "topic": topic,
            "question": question,
            "instructions": instructions
        })

        st.markdown(response)