from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

docs = open("rag_docs/policies.txt").read().split("\n")
emb = model.encode(docs)

index = faiss.IndexFlatL2(emb.shape[1])
index.add(np.array(emb))

def get_policy_answer(query):
    q = model.encode([query])
    D, I = index.search(np.array(q), 1)
    return docs[I[0][0]]
