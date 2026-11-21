from pathlib import Path

def load_document(path : str) -> str:
    return Path(path).read_text(encoding='utf-8')

def chunk_text(text: str, chunk_size:int = 200):
    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

document = load_document("data/company_policy.txt")
chunks = chunk_text(document)

for i,chunk in enumerate(chunks):
    print(f"\n--- Chunk {i} ---\n")
    print(chunk)