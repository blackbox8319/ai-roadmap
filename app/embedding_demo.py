from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

text = "Employees receive 20 paid leave days per year."

embedding = model.encode(text)
print("Text:")
print(text)

print("\nEmbedding:")
print(embedding)

print("\n Number of dimensions in the embedding:", len(embedding))