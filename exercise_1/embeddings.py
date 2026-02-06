import ollama

text = "RAG helps LLMs answer with external data"

response = ollama.embeddings(
    model="nomic-embed-text",
    prompt=text
)

embedding = response["embedding"]

print("Embedding length:", len(embedding))
print("First 10 values:", embedding[:10])
