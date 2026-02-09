from langchain_ollama import OllamaLLM
from langchain_groq import ChatGroq
from src.config.settings import settings

def get_llm():
    """Initialize and return LLM instance based on flag"""
    if settings.USE_OLLAMA:
        return OllamaLLM(model=settings.OLLAMA_MODEL)
    else:
        return ChatGroq(api_key=settings.GROQ_API_KEY, model=settings.GROQ_MODEL)
