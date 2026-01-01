import google.generativeai as genai
from pathlib import Path
import os

# API key via environment variable
genai.configure(api_key=os.getenv("AIzaSyD_zp0Xmb6c42a6fG0mLZfb9hXFVUKv7sE"))

# ✅ FINAL MODEL
model = genai.GenerativeModel("models/gemini-2.5-flash")

def load_prompt(name: str, data: dict) -> str:
    template = Path(f"llm_layer/prompts/{name}.txt").read_text(encoding="utf-8")
    for k, v in data.items():
        template = template.replace(f"{{{{{k}}}}}", str(v))
    return template

def generate_reply(prompt: str) -> str:
    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.3,
            "top_p": 0.85,
            "max_output_tokens": 1200,
        }
    )

    text = ""

    if hasattr(response, "candidates") and response.candidates:
        parts = response.candidates[0].content.parts
        text = "".join([p.text for p in parts if hasattr(p, "text")]).strip()
    elif response.text:
        text = response.text.strip()

    # 🔥 FINAL SAFETY: incomplete sentence fix
    if text and not text.strip().endswith(("।", ".", "hoon.", "hai.")):
        text += "\n\nAgar chaho toh main aapke liye GST due date reminder aur compliance planning bhi set kar sakta hoon."

    return text

