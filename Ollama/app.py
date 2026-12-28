import streamlit as st
from crewai import Agent, Task, Crew #import these classes from crew AI

st.title("Use LocalLLM with CrewAI!")

prompt = st.text_area(label="Enter your prompt")
button = st.button("Generate")

if button:
    if prompt:
        agent = Agent(
            role="Assistant",
            goal="Provide helpful response based on user input",
            backstory="This agent assist users by generating responses using a local LLM",
            llm="ollama/llama3.1"
        )

        task = Task(
            description=f"Generate a response based on user input: {prompt}",
            expected_output="The generated response will be a list.",
            agent=agent
        )

        crew = Crew(agents=[agent], tasks=[task])

        result=crew.kickoff()

        st.markdown(str(result))