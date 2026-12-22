import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_community.llms import Ollama
from langchain_classic.chains import LLMChain
from langchain_text_splitters import RecursiveCharacterTextSplitter

st.title("Text Summarizer with Chunking!")

long_text = st.text_area(label="paste your long text here", height=300)
button = st.button("Summarize")

if button:
    if long_text:
        llm = Ollama(model='llama3.1')

        template = """You are a useful assistant. Please summarize the following text: 
        
        Text = {text}

        Provide a concise summary.
        """

        prompt_template = PromptTemplate(template=template, input_variables=["text"])

        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        chunks = text_splitter.create_documents([long_text])
        st.markdown(chunks)

        summaries = []

        for chunk in chunks:
            chain = LLMChain(llm = llm, prompt=prompt_template)
            st.markdown(chunk.page_content)
            summary = chain.run(chunk.page_content)
            summaries.append(summary)

        final_summary = "\n\n".join(summaries)
        st.markdown(final_summary)
        combined_final_summary = llm(f"Combine the following summary into one concise summary: \n\n{final_summary}")
        st.subheader("Final Summary:")
        st.markdown(combined_final_summary)
