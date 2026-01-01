from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

# -------------------------
# CUSTOM MODULES
# -------------------------
from knowledge_brain.search import search_knowledge
from orchestrator.intent_detector import detect_intent
from orchestrator.entity_extractor import extract_entities

from orchestrator.decision_flow import (
    handle_income_tax_case,
    handle_gst_case,
    handle_gst_late_case,
    handle_gst_calculation,
    handle_company_law_case,
    handle_company_compliance_case,
    handle_compliance_calendar
)

from llm_layer.llm_engine import load_prompt, generate_reply

# -------------------------
# APP SETUP
# -------------------------
app = FastAPI(
    title="SmartCA – AI Chartered Accountant",
    version="FINAL-3.3",
    description="Natural language AI CA for Indian small businesses"
)

# 🔥 CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# REQUEST SCHEMA
class ChatRequest(BaseModel):
    message: str


# =========================
# MAIN CHAT ENDPOINT
# =========================
@app.post("/chat")
def chat(req: ChatRequest):
    text = req.message

    # 1️⃣ Detect Intent & Extract Entities
    intent = detect_intent(text)
    payload = extract_entities(text)

    print(f"DEBUG: Intent Detected -> {intent}")

    # ==================================================
    # PHASE 1: SPECIFIC INTENT HANDLERS (Calculators)
    # ==================================================
    
    # --- COMPANY LAW ---
    if intent == "company_law":
        raw = handle_company_law_case(payload)
        prompt = load_prompt("company_law", raw)
        return {
            "intent": "company_law",
            "reply": generate_reply(prompt),
            "raw": raw
        }

    # --- COMPANY COMPLIANCE ---
    if intent == "company_compliance":
        raw = handle_company_compliance_case(payload)
        prompt = load_prompt("company_compliance", raw)
        return {
            "intent": "company_compliance",
            "reply": generate_reply(prompt),
            "raw": raw
        }

    # --- COMPLIANCE CALENDAR ---
    if intent == "compliance_calendar":
        raw = handle_compliance_calendar(payload)
        prompt = load_prompt("compliance_calendar", raw)
        return {
            "intent": "compliance_calendar",
            "reply": generate_reply(prompt),
            "raw": raw
        }

    # --- INCOME TAX ---
    if intent == "income_tax":
        raw = handle_income_tax_case(payload)
        context_data = {
            "section": raw["section_applied"],
            "income": int(raw["presumptive_income"]),
            "old_tax": int(raw["old_regime_tax"]),
            "new_tax": int(raw["new_regime_tax"]),
            "itr": raw["itr"]
        }
        prompt = load_prompt("income_tax", context_data)
        return {
            "intent": "income_tax",
            "reply": generate_reply(prompt),
            "raw": raw
        }

    # --- GST REGISTRATION ---
    if intent == "gst":
        raw = handle_gst_case(payload)
        prompt = load_prompt("gst", {
            "gst_required": raw.get("gst_required"),
            "scheme": raw.get("scheme", "Not Applicable"),
            "returns": ", ".join(raw.get("returns", [])) or "Not Applicable"
        })
        return {
            "intent": "gst",
            "reply": generate_reply(prompt),
            "raw": raw
        }

    # --- GST CALCULATION ---
    if intent == "gst_calculation":
        raw = handle_gst_calculation(payload)
        prompt = load_prompt("gst_calculation", {
            "taxable_value": raw["taxable_value"],
            "gst_rate": raw["gst_rate"],
            "output_tax": raw["output_tax"],
            "input_itc": raw["input_itc"],
            "net_gst_payable": raw["net_gst_payable"],
            "cgst": raw["tax_breakup"].get("cgst", 0),
            "sgst": raw["tax_breakup"].get("sgst", 0),
            "igst": raw["tax_breakup"].get("igst", 0)
        })
        return {
            "intent": "gst_calculation",
            "reply": generate_reply(prompt),
            "raw": raw
        }

    # --- GST PENALTY ---
    if intent == "gst_penalty":
        raw = handle_gst_late_case(payload)
        prompt = load_prompt("gst_penalty", {
            "return_type": raw["return_type"],
            "days_late": raw["days_late"],
            "late_fee": raw["late_fee"],
            "interest": raw["interest"],
            "total_penalty": raw["total_penalty"]
        })
        return {
            "intent": "gst_penalty",
            "reply": generate_reply(prompt),
            "raw": raw
        }

    # ==================================================
    # PHASE 2: KNOWLEDGE BASE SEARCH (RAG) - [UPDATED]
    # ==================================================
    
    print("DEBUG: Checking Knowledge Base...")
    knowledge_chunks = search_knowledge(text)

    if knowledge_chunks:
        # ✅ FIX 1: Proper Context Loading with c.get('text')
        context = "\n\n".join([
            f"""
Source: {c.get('source')}
Level: {c.get('level')}
Chapter: {c.get('chapter')}
Page: {c.get('page')}

CONTENT: {c.get('text')}
"""
            for c in knowledge_chunks
        ])

        # ✅ FIX 2: Strong CA-Style Prompt
    prompt = f"""
    You are a Chartered Accountant and ICAI faculty.

   You MUST answer from the ICAI study material below.
   If concepts are present, you MUST answer.
   DO NOT say "not available".

    ICAI STUDY MATERIAL:
   {context}

    QUESTION:
    {text}

    Instructions:
    - Mention relevant SA / Section
    - Explain in exam-oriented language
     - Mention why consistency & comparability matter
     - Cite level (Foundation / Intermediate)
"""


    reply = generate_reply(prompt)
        
    return {
            "intent": "knowledge_answer",
            "reply": reply,
            "sources": knowledge_chunks
        }

    # ==================================================
    # PHASE 3: FALLBACK → COMBINED ADVICE
    # ==================================================
    
    print("DEBUG: Using Fallback Logic")
    income_raw = handle_income_tax_case(payload)
    gst_raw = handle_gst_case(payload)
    penalty_raw = handle_gst_late_case(payload)

    prompt = load_prompt("combined", {
        "income_section": income_raw.get("section_applied"),
        "income_amount": int(income_raw.get("presumptive_income", 0)),
        "itr": income_raw.get("itr"),
        "audit_required": "Yes" if income_raw.get("audit_required") else "No",

        "gst_required": "Yes" if gst_raw.get("gst_required") else "No",
        "gst_scheme": gst_raw.get("scheme", "Not Applicable"),
        "gst_returns": ", ".join(gst_raw.get("returns", [])) or "Not Applicable",

        "return_type": penalty_raw.get("return_type"),
        "days_late": penalty_raw.get("days_late"),
        "total_penalty": int(penalty_raw.get("total_penalty", 0))
    })

    reply = generate_reply(prompt)

    return {
        "intent": "combined_advice",
        "reply": reply,
        "raw": {
            "income_tax": income_raw,
            "gst": gst_raw,
            "gst_penalty": penalty_raw
        }
    }