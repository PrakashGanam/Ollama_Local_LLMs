# Ollama Local LLM Experiments

A collection of small Python experiments for running language models locally with
[Ollama](https://ollama.com/), Streamlit, CrewAI, LangChain, and Hugging Face
Transformers. These are learning examples rather than one integrated application;
each script may have its own dependencies and setup.

## Main app

[`app.py`](app.py) is a Streamlit interface that accepts a prompt and asks a
CrewAI agent to generate a response using the local `llama3.1` model through
Ollama.

### Run it

1. Install [Python](https://www.python.org/downloads/) and
   [Ollama](https://ollama.com/download).
2. Start Ollama and download the model:

   ```powershell
   ollama pull llama3.1
   ```

3. From this project directory, create and activate a virtual environment and
   install the main app dependencies:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   pip install streamlit crewai
   ```

4. Start the app:

   ```powershell
   streamlit run app.py
   ```

   Streamlit prints a local URL to open in your browser. Keep Ollama running
   while using the app.

If PowerShell blocks virtual-environment activation, use the activation
instructions appropriate for your machine or run the commands from Command
Prompt instead.

## Other examples

- `chat.py`, `streamlittest.py`, and `streamlitcodeex.py`: direct Ollama and
  Streamlit examples.
- `langchain*.py` and `lc_*.py`: prompt, chain, and text-chunking experiments
  using LangChain.
- `imageprocess.py` and `imageupload.py`: image-description experiments with
  Ollama's vision model.
- `readpdf.py`: a PDF question-answering experiment.
- `chat_with_diary.py`: a local diary and chat experiment; it reads and writes
  `diary.json` in the working directory.
- `Storytelling.py`: a two-agent CrewAI story-writing and editing example.
- `hf_models.py`: text generation with a model downloaded from Hugging Face.
- `fine_tune/` and `use_trained_model/`: experimental model fine-tuning and
  inference scripts. Fine-tuning needs additional ML packages, a compatible
  GPU setup, model downloads, and local training data.

These examples do not all share a dependency list. Install the packages needed
by the particular script you want to run; the main app instructions above cover
`app.py` only.

## Before publishing changes

Commit source code and documentation you intend to share. Do not commit local
virtual environments, Python caches, secrets, personal diary/training data,
downloaded model files, or fine-tuning outputs. The repository `.gitignore`
excludes common local artifacts, including the fine-tuning data files and PDFs
in `docs/` (include those only if you have permission to redistribute them).
The older local setup note is also excluded because the instructions above
replace it. Review any sample images and documents to make sure you have
permission to publish them.
