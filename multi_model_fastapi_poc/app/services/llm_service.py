from app.clients.groq_client import GroqClient
from app.clients.openai_client import OpenAIClient
from app.clients.ollama_client import OllamaClient
from app.clients.huggingface_client import HuggingFaceClient

class LLMService:
    def __init__(self):
        self.clients = {
            "groq": GroqClient(),
            "openai": OpenAIClient(),
            "ollama": OllamaClient(),
            "huggingface": HuggingFaceClient()
        }
    
    def generate_response(self, model_type: str, prompt: str) -> str:
        client = self.clients.get(model_type)
        if not client:
            raise ValueError(f"Invalid model_type: {model_type}")
        return client.generate(prompt)
