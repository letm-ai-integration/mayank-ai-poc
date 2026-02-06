import faiss
import numpy as np
import ollama
import os
from config.settings import (
    EMBEDDING_MODEL,
    FAISS_INDEX_PATH,
    CHUNKS_PATH,
    MAX_CONTEXT_CHARS,
    TOP_K,
)
from src.tools.embed_and_store import run_embedding

if not os.path.exists(FAISS_INDEX_PATH) or not os.path.exists(CHUNKS_PATH):
    print("Vector store files not found. Initializing...")
    run_embedding()

_index = None
_chunks = None


def get_vector_store():
    global _index, _chunks
    if _index is None or _chunks is None:
        _index = faiss.read_index(FAISS_INDEX_PATH)
        _chunks = np.load(CHUNKS_PATH, allow_pickle=True)
    return _index, _chunks


def rag_search(query: str) -> str:
    query_emb = ollama.embeddings(model=EMBEDDING_MODEL, prompt=query)["embedding"]

    query_emb = np.array([query_emb]).astype("float32")
    faiss.normalize_L2(query_emb)

    index, chunks = get_vector_store()
    _, indices = index.search(query_emb, TOP_K)

    context = ""
    for i in indices[0]:
        if len(context) < MAX_CONTEXT_CHARS:
            context += chunks[i] + "\n"

    return context
