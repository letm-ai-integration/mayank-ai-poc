from langchain_openai import ChatOpenAI
from app.config.settings import settings

class OpenAIClient:
    def __init__(self):
        self.llm = ChatOpenAI(api_key=settings.OPENAI_API_KEY, model=settings.OPENAI_MODEL)
    
    def generate(self, prompt: str) -> str:
        response = self.llm.invoke(prompt)
        return response.content
