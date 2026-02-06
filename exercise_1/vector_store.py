import ollama
import faiss
import numpy as np

documents = [
    "RAG combines retrieval with generation",
    "LLMs generate human-like text",
    "FAISS is a vector database",
    "Ollama runs LLMs locally"
]

embeddings = []

for doc in documents:
    response = ollama.embeddings(
        model="nomic-embed-text",
        prompt=doc
    )
    embeddings.append(response["embedding"])

embeddings = np.array(embeddings).astype("float32")

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

print("Vectors stored in FAISS:", index.ntotal)
