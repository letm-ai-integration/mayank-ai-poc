import os
from dotenv import load_dotenv

load_dotenv()

# ===== LLM =====
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL")
LLM_MODEL_NAME = os.getenv("LLM_MODEL_NAME")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")

# ===== RAG =====
TOP_K = int(os.getenv("TOP_K", 2))
MAX_CONTEXT_CHARS = int(os.getenv("MAX_CONTEXT_CHARS", 1200))

# ===== PATHS =====
FAISS_INDEX_PATH = os.getenv("FAISS_INDEX_PATH")
CHUNKS_PATH = os.getenv("CHUNKS_PATH")
PDF_PATH = os.getenv("PDF_PATH")
