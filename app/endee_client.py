import requests
from app.config import ENDEE_BASE_URL

def create_index(index_name, dim):
    url = f"{ENDEE_BASE_URL}/indexes"
    payload = {
        "name": index_name,
        "dimension": dim,
        "metric": "cosine"
    }
    requests.post(url, json=payload)

def insert_vectors(index_name, vectors):
    url = f"{ENDEE_BASE_URL}/indexes/{index_name}/vectors"
    requests.post(url, json=vectors)

def search_raw(index_name, vector, top_k=3):
    url = f"{ENDEE_BASE_URL}/indexes/{index_name}/search"
    payload = {
        "vector": vector,
        "top_k": top_k
    }
    response = requests.post(url, json=payload)
    return response.text

