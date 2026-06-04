from fastapi import FastAPI, UploadFile, File, Form
from resume_parser import extract_resume_text
from ai_analyzer import generate_analysis
from interview_generator import generate_interview_questions
from ats_matcher import calculate_ats_score
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os

# Create FastAPI app
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# 🔥 SERVE FRONTEND PROPERLY
# =========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

# Serve static files (CSS + JS)
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

# Serve index.html on homepage
@app.get("/")
async def serve_frontend():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))


# =========================
# Day 2 – Extract Resume Text
# =========================
@app.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...)):
    extracted_text = extract_resume_text(file.file, file.filename)

    return {
        "filename": file.filename,
        "extracted_text": extracted_text
    }


# =========================
# Day 3 – AI Resume Analysis
# =========================
@app.post("/analyze-resume/")
async def analyze_resume(file: UploadFile = File(...)):
    resume_text = extract_resume_text(file.file, file.filename)
    analysis = generate_analysis(resume_text)

    return {
        "filename": file.filename,
        "analysis": analysis
    }


# =========================
# Day 6 – ATS Matching
# =========================
@app.post("/ats-match/")
async def ats_match(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    resume_text = extract_resume_text(file.file, file.filename)
    ats_result = calculate_ats_score(resume_text, job_description)

    return {
        "filename": file.filename,
        "ats_analysis": ats_result
    }


# =========================
# Day 7 – FULL ANALYSIS (FINAL)
# =========================
@app.post("/full-analysis/")
async def full_analysis(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    resume_text = extract_resume_text(file.file, file.filename)

    analysis = generate_analysis(resume_text)
    detected_skills = analysis.get("detected_skills", [])

    interview_questions = generate_interview_questions(detected_skills[:5])
    ats_result = calculate_ats_score(resume_text, job_description)

    return {
        "filename": file.filename,
        "analysis": {
            "detected_skills": detected_skills,
            "resume_score": analysis.get("resume_score", 0),
            "resume_level": analysis.get("resume_level", "Unknown"),
            "suggestion": analysis.get("suggestion", ""),
            "interview_questions": interview_questions
        },
        "ats_analysis": ats_result
    }