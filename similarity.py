from sentence_transformers import SentenceTransformer
import faiss
import json
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

data = json.load(open("dataset/bfsi_alpaca.json"))

texts = [d["instruction"] for d in data]
embeddings = model.encode(texts)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(np.array(embeddings))

def find_best_match(query):
    q_emb = model.encode([query])
    D, I = index.search(np.array(q_emb), 1)

    if D[0][0] < 0.6:
        return data[I[0][0]]["output"]
    else:
        return None
