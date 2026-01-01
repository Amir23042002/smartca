import os
import json
import re

# ===== PATHS (tumhare structure ke hisaab se) =====
PAGE_DIR = "chunks/page_chunks"
OUT_DIR = "chunks/concept_chunks"

os.makedirs(OUT_DIR, exist_ok=True)

# ===== STRONG ICAI-SAFE SECTION DETECTION =====
SECTION_PATTERN = re.compile(
    r"(Section\s+\d+[A-Z]*|Sec\.?\s*\d+[A-Z]*|\b\d{1,3}[A-Z]{0,2}\b\s*–)",
    re.IGNORECASE
)

# ===== CORE LOGIC =====
def merge_pages_into_concepts(pages):
    concepts = []
    current = {
        "section": None,
        "content": ""
    }

    for page in pages:
        # safety check
        if "text" not in page:
            continue

        text = page["text"].strip()

        # ignore junk / very small pages (index, watermark)
        if len(text) < 300:
            continue

        matches = SECTION_PATTERN.findall(text)

        if matches:
            # new section detected
            if current["content"]:
                concepts.append(current)

            current = {
                "section": matches[0],
                "content": text
            }
        else:
            # continuation of previous section
            if current["content"]:
                current["content"] += "\n" + text
            else:
                current["content"] = text

    # append last section
    if current["content"]:
        concepts.append(current)

    return concepts


# ===== MAIN RUN =====
def main():
    if not os.path.exists(PAGE_DIR):
        print(f"❌ Page chunks folder not found: {PAGE_DIR}")
        return

    files = [f for f in os.listdir(PAGE_DIR) if f.endswith(".json")]

    if not files:
        print("❌ No page-chunk JSON files found")
        return

    for file in files:
        print(f"Concept merging: {file}")

        in_path = os.path.join(PAGE_DIR, file)

        with open(in_path, "r", encoding="utf-8") as f:
            pages = json.load(f)

        concepts = merge_pages_into_concepts(pages)

        out_path = os.path.join(OUT_DIR, file)

        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(concepts, f, indent=2, ensure_ascii=False)

        print(f"  → {len(concepts)} concepts created")

    print("✅ Concept-wise chunking done successfully")


# ===== ENTRY POINT =====
if __name__ == "__main__":
    main()
