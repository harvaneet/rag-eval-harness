"""Settings for the RAG chatbot. Change MODEL to swap the LLM."""
from pathlib import Path

MODEL = "llama3.2"
DOCS_DIR = Path(__file__).resolve().parent.parent / "data" / "docs"
CHUNK_WORDS = 500
TOP_K = 4
FALLBACK = "I don't know based on the pytest docs."
