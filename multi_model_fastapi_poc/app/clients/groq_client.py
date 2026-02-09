from langchain_groq import ChatGroq
from app.config.settings import settings

class GroqClient:
    def __init__(self):
        self.llm = ChatGroq(api_key=settings.GROQ_API_KEY, model=settings.GROQ_MODEL)
    
    def generate(self, prompt: str) -> str:
        response = self.llm.invoke(prompt)
        return response.content
