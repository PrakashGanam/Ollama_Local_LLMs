import contextlib
import io
import re

import ollama as olma
import streamlit as st

st.title("Ollama!")
prompt = st.text_area(label="Write your prompt.")

if st.button("Okay"):
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        try:
            with st.spinner("Waiting for Ollama to generate code..."):
                response = olma.generate(
                    model="llama3.1",
                    prompt=prompt + "\nReturn Python code only. Use print() to show the result.",
                )
            code = response["response"].strip()
            code = re.sub(r"^```(?:python)?\s*|\s*```$", "", code, flags=re.IGNORECASE).strip()
            st.code(code, language="python")
            st.info("Generated code received. Running it now...")
            stdout = io.StringIO()
            stderr = io.StringIO()

            try:
                with st.spinner("Executing generated code..."):
                    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                        exec(code, {})
            except Exception as error:
                st.error(f"Error executing generated code: {error}")
            else:
                output = stdout.getvalue()
                error_output = stderr.getvalue()
                st.subheader("Output")
                st.code(output or "(No output: generated code did not call print().)")
                if error_output:
                    st.text("Standard error:")
                    st.code(error_output)
                st.session_state["response"] = code
        except Exception as error:
            st.error(f"Could not generate code. Check that Ollama is running and llama3.1 is installed. Details: {error}")

if "response" in st.session_state:
    question = st.text_area(label="Write your question")
    if st.button("ASK"):
        try:
            explanation_prompt = (
                f"Explain this code in relation to the question: {question}\n\n"
                f"Code:\n{st.session_state['response']}"
            )
            answer = olma.generate(model="llama3.1", prompt=explanation_prompt)
            st.markdown(answer["response"])
        except Exception as error:
            st.error(f"Could not get an explanation: {error}")