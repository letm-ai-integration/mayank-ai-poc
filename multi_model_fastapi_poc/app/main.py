from fastapi import FastAPI
from app.routers import chat

app = FastAPI(title="Multi-Model API")

app.include_router(chat.router)

@app.get("/")
async def root():
    return {"message": "Multi-Model API", "models": ["groq", "ollama", "openai", "huggingface"]}
