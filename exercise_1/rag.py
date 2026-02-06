import ollama
import faiss
import numpy as np

data = [
    "RAG stands for Retrieval Augmented Generation.",
    "RAG improves LLM responses by adding external knowledge.",
    "RAG combines information retrieval with text generation.",
    "FAISS is a vector database used for semantic search.",
    "Ollama allows running large language models locally.",
]

doc_embeddings = []

for doc in data:
    emb = ollama.embeddings(model="nomic-embed-text", prompt=doc)["embedding"]
    doc_embeddings.append(emb)

doc_embeddings = np.array(doc_embeddings).astype("float32")

faiss.normalize_L2(doc_embeddings)

dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)
index.add(doc_embeddings)


query = input("Ask your question: ")

query_embedding = ollama.embeddings(model="nomic-embed-text", prompt=query)["embedding"]

query_embedding = np.array([query_embedding]).astype("float32")
faiss.normalize_L2(query_embedding)


k = 3
scores, indices = index.search(query_embedding, k)

retrieved_docs = [data[i] for i in indices[0]]

print("Retrieved Context from emeddings")
for doc in retrieved_docs:
    print("-", doc)


context = "\n".join(retrieved_docs)

prompt = f"""
Answer the question using ONLY the context below.
If the answer is not present, say "I don't know".

Context:
{context}

Question:
{query}
"""

response = ollama.chat(model="llama3", messages=[{"role": "user", "content": prompt}])

print("llm response:")
print(response["message"]["content"])
