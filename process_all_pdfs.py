import os
import pdfplumber

BASE_PDF_DIR = "data/raw_pdfs"
OUTPUT_DIR = "data/cleaned_text"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def extract_text_from_pdf(pdf_path):
    full_text = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text.append(text)
    return "\n".join(full_text)


for level in os.listdir(BASE_PDF_DIR):
    level_path = os.path.join(BASE_PDF_DIR, level)
    if not os.path.isdir(level_path):
        continue

    for subject in os.listdir(level_path):
        subject_path = os.path.join(level_path, subject)
        if not os.path.isdir(subject_path):
            continue

        for file in os.listdir(subject_path):
            if not file.lower().endswith(".pdf"):
                continue

            pdf_path = os.path.join(subject_path, file)
            print(f"Processing: {level}/{subject}/{file}")

            try:
                text = extract_text_from_pdf(pdf_path)

                output_filename = f"{level}_{subject}_{file.replace('.pdf', '.txt')}"
                output_path = os.path.join(OUTPUT_DIR, output_filename)

                with open(output_path, "w", encoding="utf-8") as f:
                    f.write(text)

            except Exception as e:
                print(f"❌ Failed: {file} | Error: {e}")

print("✅ ALL PDFs processed successfully")
