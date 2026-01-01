import os
import json
import faiss
import pickle
from sentence_transformers import SentenceTransformer

# ================= CONFIG =================
CONCEPT_DIR = "../chunks/concept_chunks"
DB_DIR = "vector_db"

INDEX_PATH = os.path.join(DB_DIR, "ca_law.index")
META_PATH = os.path.join(DB_DIR, "metadata.pkl")

os.makedirs(DB_DIR, exist_ok=True)

model = SentenceTransformer("all-MiniLM-L6-v2")

texts = []
metadata = []

# ================= LOAD CONCEPTS =================
for file in os.listdir(CONCEPT_DIR):
    if not file.endswith(".json"):
        continue

    with open(os.path.join(CONCEPT_DIR, file), "r", encoding="utf-8") as f:
        concepts = json.load(f)

    for c in concepts:
        content = c.get("content", "").strip()

        if len(content) < 200:
            continue

        texts.append(content)

        metadata.append({
            "text": content,
            "source": "ICAI",
            "level": c.get("level", "Unknown"),          # Foundation / Intermediate
            "paper": c.get("paper", "Unknown"),          # Auditing, Law, Tax
            "standard": c.get("standard"),               # SA 700, Sec 44AD etc
            "topic": c.get("topic"),
            "chapter": c.get("chapter"),
            "page": c.get("page"),
            "file": file
        })

print(f"✅ Total valid concepts embedded: {len(texts)}")

# ================= BUILD VECTOR DB =================
embeddings = model.encode(texts, show_progress_bar=True)

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

faiss.write_index(index, INDEX_PATH)

with open(META_PATH, "wb") as f:
    pickle.dump(metadata, f)

print("✅ Vector DB rebuilt successfully")
print(f"📦 Index: {INDEX_PATH}")
print(f"📦 Metadata: {META_PATH}")
