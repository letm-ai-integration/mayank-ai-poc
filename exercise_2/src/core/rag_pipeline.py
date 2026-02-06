from src.tools.rag_tool import rag_search
from src.llm.ollama_client import generate


def answer_query(query: str) -> str:
    context = rag_search(query)

    prompt = f"""
Use only the context below to answer.
If not found, say "Not found in the document".

Context:
{context}

Question:
{query}
"""
    return generate(prompt)
