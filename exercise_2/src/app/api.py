from fastapi import FastAPI
from pydantic import BaseModel
from src.core.rag_pipeline import answer_query

app = FastAPI(title="RAG API", description="FastAPI for RAG System")

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    answer: str

@app.post("/ask", response_model=QueryResponse)
async def ask(request: QueryRequest):
    answer = answer_query(request.query)
    return QueryResponse(answer=answer)

@app.get("/health")
async def health():
    return {"status": "ok"}
