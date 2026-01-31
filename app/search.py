from app.embedder import embed_texts
from app.endee_client import search_raw
from app.config import INDEX_NAME

query = input("Enter search query: ")

query_vector = embed_texts([query])[0]
response_text = search_raw(INDEX_NAME, query_vector)

print("\n🔍 Raw response from Endee:")
print(response_text)
