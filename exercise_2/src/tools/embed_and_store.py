import ollama
import faiss
import numpy as np
import os
from src.core.utils import load_pdf, chunk_text
from config.settings import PDF_PATH, EMBEDDING_MODEL, FAISS_INDEX_PATH, CHUNKS_PATH


def run_embedding():
    print(f"Creating vector store from {PDF_PATH}...")
    
    # Ensure vector_store directory exists
    os.makedirs(os.path.dirname(FAISS_INDEX_PATH), exist_ok=True)

    text = load_pdf(PDF_PATH)
    chunks = chunk_text(text)

    embeddings = []
    for chunk in chunks:
        emb = ollama.embeddings(model=EMBEDDING_MODEL, prompt=chunk)["embedding"]
        embeddings.append(emb)

    embeddings = np.array(embeddings).astype("float32")
    faiss.normalize_L2(embeddings)

    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)

    faiss.write_index(index, FAISS_INDEX_PATH)
    np.save(CHUNKS_PATH, np.array(chunks))

    print("PDF processed and vector store created")


if __name__ == "__main__":
    run_embedding()
