from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
GROQ_MODEL = os.getenv("GROQ_MODEL")
OPENAI_MODEL = os.getenv("OPENAI_MODEL")
HUGGINGFACE_MODEL = os.getenv("HUGGINGFACE_MODEL")
