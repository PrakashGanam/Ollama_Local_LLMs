import ollama
import streamlit as st

st.title("Image Describer!")

uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image_bytes = uploaded_file.getvalue()
    st.image(uploaded_file, caption="Uploaded Image", width='content')

    try:
        with st.spinner("Waiting for Ollama to describe the image..."):
            response = ollama.chat(
                model='llava:7b',
                messages=[{
                    'role': 'user',
                    'content': 'Describe the image',
                    'images': [image_bytes],
                }],
            )

        content = response.message.content
        if content:
            st.markdown(content)
        else:
            st.warning("Ollama returned an empty description.")
    except Exception as e:
        st.error(f"Ollama request failed: {e}. Check that Ollama is running and the 'llava:7b' model is installed.")

