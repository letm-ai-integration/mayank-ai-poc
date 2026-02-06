from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GROQ_API_KEY: str
    OPENAI_API_KEY: str
    HUGGINGFACE_API_KEY: str
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.1:latest"
    GROQ_MODEL: str = "llama-3.1-70b-versatile"
    OPENAI_MODEL: str = "gpt-3.5-turbo"
    HUGGINGFACE_MODEL: str = "microsoft/DialoGPT-medium"
    
    class Config:
        env_file = ".env"

settings = Settings()
