from fastapi import APIRouter, HTTPException
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatOllama
import requests
from app.models.schemas import ChatRequest, ChatResponse
from app.config.settings import settings

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        if request.model_type == "groq":
            llm = ChatGroq(api_key=settings.GROQ_API_KEY, model=settings.GROQ_MODEL)
            response = llm.invoke(request.prompt)
            return ChatResponse(response=response.content)
        
        elif request.model_type == "ollama":
            llm = ChatOllama(base_url=settings.OLLAMA_BASE_URL, model=settings.OLLAMA_MODEL)
            response = llm.invoke(request.prompt)
            return ChatResponse(response=response.content)
        
        elif request.model_type == "openai":
            llm = ChatOpenAI(api_key=settings.OPENAI_API_KEY, model=settings.OPENAI_MODEL)
            response = llm.invoke(request.prompt)
            return ChatResponse(response=response.content)
        
        elif request.model_type == "huggingface":
            headers = {"Authorization": f"Bearer {settings.HUGGINGFACE_API_KEY}"}
            api_url = f"https://api-inference.huggingface.co/models/{settings.HUGGINGFACE_MODEL}"
            payload = {"inputs": request.prompt}
            response = requests.post(api_url, headers=headers, json=payload)
            
            if response.status_code != 200:
                return ChatResponse(response=f"HuggingFace API Error: {response.status_code}")
            
            result = response.json()
            if isinstance(result, list) and len(result) > 0:
                return ChatResponse(response=result[0].get("generated_text", str(result)))
            return ChatResponse(response=str(result))
        
        else:
            raise HTTPException(status_code=400, detail="Invalid model_type")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
