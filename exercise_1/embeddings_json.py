import ollama
import json

text = "RAG helps LLMs answer with external data"

response = ollama.embeddings(
    model="nomic-embed-text",
    prompt=text
)

embedding = response["embedding"]

with open("embedding.json", "w") as f:
    json.dump(embedding, f, indent=2)

print("Embedding saved to embedding.json")
