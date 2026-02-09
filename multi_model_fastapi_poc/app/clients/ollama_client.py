from langchain_community.chat_models import ChatOllama
from app.config.settings import settings

class OllamaClient:
    def __init__(self):
        self.llm = ChatOllama(base_url=settings.OLLAMA_BASE_URL, model=settings.OLLAMA_MODEL)
    
    def generate(self, prompt: str) -> str:
        response = self.llm.invoke(prompt)
        return response.content
