import spacy
import spacy.cli
import numpy as np
import time

nlp = spacy.load("en_core_web_md")

def calculate_similarity(text1, text2):
    vector1 = nlp(text1).vector
    vector2 = nlp(text2).vector
    similarity = vector1 @ vector2 / (np.linalg.norm(vector1) * np.linalg.norm(vector2))

text1 = """This website and its courseware are provided by Udemy. IBM does not sponsor, endorse, approve, or control this platform or its content. All courseware reflects the views of the platform provider and/or content creators alone and should not be interpreted as representing IBM's policies, positions, or business practices.



What you will learn:

Use Ollama from Python: chat, streaming, generation.
Build Streamlit UIs on top of local models.
Add vision: images with multimodal models (e.g. LLaVA-style flows).
Handle video: frames, Whisper transcription, Q&A over audio.
Do PDF Q&A and document-grounded prompts.
Use LangChain: Ollama integration, templates, LLMChain, multi-input prompts.
Chunk long text and summarize with map-style workflows.
Use spaCy embeddings: similarity, semantic search, RAG over long text.
Build note/diary style personal knowledge apps."""

text2 = """This website and its courseware are provided by Udemy. IBM does not sponsor, endorse, approve, or control this platform or its content. All courseware reflects the views of the platform provider and/or content creators alone and should not be interpreted as representing IBM's policies, positions, or business practices.



What you will learn:

Use Ollama from Python: chat, streaming, generation.
Build Streamlit UIs on top of local models.
Add vision: images with multimodal models (e.g. LLaVA-style flows).
Handle video: frames, Whisper transcription, Q&A over audio.
Do PDF Q&A and document-grounded prompts.
Use LangChain: Ollama integration, templates, LLMChain, multi-input prompts.
Chunk long text and summarize with map-style workflows.
Use spaCy embeddings: similarity, semantic search, RAG over long text.
Build note/diary style personal knowledge apps."""

start = time.time()

for i in range(100):
    similarity_score = calculate_similarity(text1, text2)
end = time.time()
print(end-start)
if similarity_score is not None:
    print(f"Similarity between the texts: {similarity_score:.4f}")
else:
    print("Similarity score is None")