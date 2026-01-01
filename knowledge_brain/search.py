import os
import faiss
import pickle
from sentence_transformers import SentenceTransformer

# ================= CONFIG =================
MODEL_NAME = "all-MiniLM-L6-v2"

BASE_DIR = os.path.dirname(__file__)
DB_DIR = os.path.join(BASE_DIR, "vector_db")

INDEX_PATH = os.path.join(DB_DIR, "ca_law.index")
META_PATH = os.path.join(DB_DIR, "metadata.pkl")

TOP_K = 5

# ================= LOAD =================
model = SentenceTransformer(MODEL_NAME)

index = faiss.read_index(INDEX_PATH)
with open(META_PATH, "rb") as f:
    metadata = pickle.load(f)

print(f"✅ Vector DB loaded | Total chunks: {index.ntotal}")

# ================= QUERY NORMALIZER =================
def normalize_query(text: str) -> str:
    t = text.lower()

    # ---- Auditing ----
    if "auditor" in t and "opinion" in t:
        return "SA 700 forming an opinion and reporting on financial statements"

    if "consistency" in t and "comparability" in t:
        return "consistency and comparability in auditor reporting SA 700"

    # ---- Tax examples ----
    if "44ad" in t:
        return "Section 44AD presumptive taxation eligibility"

    return text

# ================= SEARCH =================
def search_knowledge(user_text: str, k: int = TOP_K):
    if not user_text or len(user_text.strip()) < 5:
        return []

    query = normalize_query(user_text)

    q_emb = model.encode([query])
    distances, indices = index.search(q_emb, k)

    results = []

    for idx in indices[0]:
        if idx == -1:
            continue

        m = metadata[idx]

        results.append({
            "text": m.get("text"),
            "source": m.get("source"),
            "level": m.get("level"),
            "paper": m.get("paper"),
            "standard": m.get("standard"),
            "topic": m.get("topic"),
            "chapter": m.get("chapter"),
            "page": m.get("page")
        })

    return results
