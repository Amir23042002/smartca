import os
import pdfplumber
import json

PDF_DIR = "data/raw_pdfs"
OUT_DIR = "chunks/page_chunks"

os.makedirs(OUT_DIR, exist_ok=True)

def extract_pages(pdf_path):
    pages = []
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text and len(text.strip()) > 200:
                pages.append({
                    "page": i + 1,
                    "text": text.strip()
                })
    return pages


for level in os.listdir(PDF_DIR):
    level_path = os.path.join(PDF_DIR, level)
    if not os.path.isdir(level_path):
        continue

    for subject in os.listdir(level_path):
        subject_path = os.path.join(level_path, subject)
        if not os.path.isdir(subject_path):
            continue

        for file in os.listdir(subject_path):
            if not file.endswith(".pdf"):
                continue

            pdf_path = os.path.join(subject_path, file)
            print(f"Page chunking: {level}/{subject}/{file}")

            pages = extract_pages(pdf_path)

            out_name = f"{level}_{subject}_{file.replace('.pdf','.json')}"
            out_path = os.path.join(OUT_DIR, out_name)

            with open(out_path, "w", encoding="utf-8") as f:
                json.dump(pages, f, indent=2)

print("✅ Page-wise chunking done")
