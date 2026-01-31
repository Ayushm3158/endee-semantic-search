from app.embedder import embed_texts
from app.endee_client import create_index, insert_vectors
from app.config import INDEX_NAME, VECTOR_DIM

with open("data/documents.txt") as f:
    docs = [line.strip() for line in f.readlines()]

embeddings = embed_texts(docs)

vectors = [
    {"id": str(i), "values": embeddings[i], "metadata": {"text": docs[i]}}
    for i in range(len(docs))
]

create_index(INDEX_NAME, VECTOR_DIM)
insert_vectors(INDEX_NAME, vectors)

print("✅ Documents indexed successfully")
