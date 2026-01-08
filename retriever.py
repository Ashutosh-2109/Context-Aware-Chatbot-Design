import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.IndexFlatL2(384)
documents = []

def add_doc(text):
    emb = model.encode([text])
    index.add(emb)
    documents.append(text)

def retrieve(query, k=3):
    if len(documents) == 0:
        return ""
    q_emb = model.encode([query])
    _, idx = index.search(q_emb, k)
    return "\n".join([documents[i] for i in idx[0]])
