from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatOllama
import requests
from config import GROQ_API_KEY, OPENAI_API_KEY, HUGGINGFACE_API_KEY, OLLAMA_BASE_URL, OLLAMA_MODEL, GROQ_MODEL, OPENAI_MODEL, HUGGINGFACE_MODEL
import uvicorn

app = FastAPI(title="Multi-Model API")

class ChatRequest(BaseModel):
    model_type: str
    prompt: str

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        if request.model_type == "groq":
            llm = ChatGroq(api_key=GROQ_API_KEY, model=GROQ_MODEL)
            response = llm.invoke(request.prompt)
            return {"response": response.content}
        
        elif request.model_type == "ollama":
            llm = ChatOllama(base_url=OLLAMA_BASE_URL, model=OLLAMA_MODEL)
            response = llm.invoke(request.prompt)
            return {"response": response.content}
        
        elif request.model_type == "openai":
            llm = ChatOpenAI(api_key=OPENAI_API_KEY, model=OPENAI_MODEL)
            response = llm.invoke(request.prompt)
            return {"response": response.content}
        
        elif request.model_type == "huggingface":
            headers = {"Authorization": f"Bearer {HUGGINGFACE_API_KEY}"}
            api_url = f"https://router.huggingface.co/models/{HUGGINGFACE_MODEL}"
            payload = {"inputs": request.prompt}
            response = requests.post(api_url, headers=headers, json=payload)
            
            if response.status_code != 200:
                return {"response": f"HuggingFace API Error: {response.status_code} - {response.text}"}
            
            result = response.json()
            if isinstance(result, list) and len(result) > 0:
                return {"response": result[0].get("generated_text", str(result))}
            return {"response": str(result)}
        
        else:
            raise HTTPException(status_code=400, detail="Invalid model_type")
    
    except Exception as e:
        import traceback
        print(f"Error: {str(e)}")
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Multi-Model API", "models": ["groq", "ollama", "openai", "huggingface"]}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
