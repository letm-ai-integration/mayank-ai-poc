import ollama
import faiss
import numpy as np

documents = [
    "RAG stands for Retrieval Augmented Generation",
    "RAG improves LLM answers by adding external knowledge",
    "RAG combines retrieval with text generation",
    "FAISS is a vector database used for semantic search",
    "Ollama allows running LLMs locally",
]

doc_embeddings = []

for doc in documents:
    response = ollama.embeddings(model="nomic-embed-text", prompt=doc)
    doc_embeddings.append(response["embedding"])

doc_embeddings = np.array(doc_embeddings).astype("float32")

dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(doc_embeddings)

query = input("Ask your question: ")

query_embedding = ollama.embeddings(model="nomic-embed-text", prompt=query)["embedding"]

query_embedding = np.array([query_embedding]).astype("float32")

k = 2
distances, indices = index.search(query_embedding, k)

print("Most relevant documents")
for i, idx in enumerate(indices[0]):
    print(f"{i+1}. {documents[idx]}")
