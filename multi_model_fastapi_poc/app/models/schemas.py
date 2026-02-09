from pydantic import BaseModel

class ChatRequest(BaseModel):
    model_type: str
    prompt: str

class ChatResponse(BaseModel):
    response: str
