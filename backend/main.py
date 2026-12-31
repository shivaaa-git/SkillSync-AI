"""
main.py — FastAPI application entry point.
"""

import os
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from schemas import ScreeningResult, ErrorResponse
from services.analyzer import screen_resume
from utils.ai_helper import (
    analyze_with_groq, 
    get_premium_suite,
    tailor_resume_with_groq, 
    generate_cover_letter_with_groq
)
from utils.parser import extract_text_from_pdf

load_dotenv()

app = FastAPI(title="SkillSync-AI", version="1.0.0")

# --- CORS ---
# --- CORS ---
ALLOWED_ORIGINS = [
    "http://localhost:5173", 
    "http://localhost:5174", 
    "http://localhost:3000",
    "https://skill-sync-ai-nine.vercel.app",
    "https://skillify.isroot.in",
]

frontend_url = os.getenv("FRONTEND_URL")
if frontend_url:
    if frontend_url == "*":
        ALLOWED_ORIGINS = ["*"]
    else:
        # Support comma-separated URLs
        ALLOWED_ORIGINS.extend([url.strip() for url in frontend_url.split(",")])

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials="*" not in ALLOWED_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _validate_pdf_filename(resume: UploadFile) -> None:
    if not resume.filename or not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are accepted.")


async def _read_validated_resume_text(resume: UploadFile) -> str:
    _validate_pdf_filename(resume)
    pdf_bytes = await resume.read()
    return extract_text_from_pdf(pdf_bytes)


@app.get("/")
def health_check():
    return {"status": "ok", "service": "SkillSync-AI"}

@app.post("/api/analyze", response_model=ScreeningResult)
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
):
    _validate_pdf_filename(resume)
    pdf_bytes = await resume.read()
    try:
        result = await screen_resume(pdf_bytes, job_description)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/premium")
async def premium_suite(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
):
    """
    ONE-STOP PREMIUM: Returns both tailored resume and cover letter.
    """
    try:
        resume_text = await _read_validated_resume_text(resume)
        result = await get_premium_suite(resume_text, job_description)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/tailor")
async def tailor_cv(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
):
    try:
        resume_text = await _read_validated_resume_text(resume)
        tailored_markdown = await tailor_resume_with_groq(resume_text, job_description)
        return {"tailored_resume": tailored_markdown}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/cover-letter")
async def cover_letter(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
):
    try:
        resume_text = await _read_validated_resume_text(resume)
        cl_markdown = await generate_cover_letter_with_groq(resume_text, job_description)
        return {"cover_letter": cl_markdown}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
