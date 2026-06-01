from typing import Dict, List

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .config import ALLOWED_ORIGINS, MASKED_PREVIEW_LIMIT, MAX_UPLOAD_SIZE_BYTES
from .matcher import build_match_result
from .pdf_parser import PDFParseError, extract_text_from_pdf
from .pii_masker import mask_pii
from .report_generator import build_learning_path, generate_markdown_report
from .role_detector import detect_role
from .skill_extractor import extract_skills, skill_names


class Skill(BaseModel):
    name: str
    category: str


class Recommendation(BaseModel):
    skill: str
    category: str
    steps: List[str]


class MatchScores(BaseModel):
    overall_score: float
    text_similarity_score: float
    skill_coverage_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    explanation: str


class AnalyzeResponse(BaseModel):
    filename: str
    detected_role: str = Field("", description="Best-effort role title parsed from the job description.")
    masked_cv_preview: str
    pii_summary: Dict[str, int]
    cv_skills: List[Skill]
    job_skills: List[Skill]
    match: MatchScores
    recommendations: List[Recommendation]
    report_markdown: str = Field(..., description="Downloadable Markdown report content.")


app = FastAPI(
    title="CareerFit Privacy Agent API",
    description="Privacy-safe CV and job description matching with TF-IDF, skill extraction, and PII masking.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze_cv(
    cv_file: UploadFile = File(...),
    job_description: str = Form(...),
) -> AnalyzeResponse:
    if not cv_file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Upload harus berupa file PDF.")

    cleaned_job_description = job_description.strip()
    if len(cleaned_job_description) < 40:
        raise HTTPException(status_code=400, detail="Job description terlalu pendek untuk dianalisis.")

    pdf_bytes = await cv_file.read()
    if len(pdf_bytes) > MAX_UPLOAD_SIZE_BYTES:
        raise HTTPException(status_code=413, detail="Ukuran PDF maksimal 5 MB.")

    try:
        cv_text = extract_text_from_pdf(pdf_bytes)
    except PDFParseError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    masked_cv_text, pii_summary = mask_pii(cv_text)
    cv_skills = extract_skills(masked_cv_text)
    job_skills = extract_skills(cleaned_job_description)

    match_result = build_match_result(
        masked_cv_text,
        cleaned_job_description,
        skill_names(cv_skills),
        skill_names(job_skills),
    )
    recommendations = build_learning_path(match_result["missing_skills"])
    report_markdown = generate_markdown_report(
        filename=cv_file.filename,
        masked_cv_text=masked_cv_text,
        pii_summary=pii_summary,
        cv_skills=cv_skills,
        job_skills=job_skills,
        match_result=match_result,
        recommendations=recommendations,
    )

    return AnalyzeResponse(
        filename=cv_file.filename,
        detected_role=detect_role(cleaned_job_description),
        masked_cv_preview=masked_cv_text[:MASKED_PREVIEW_LIMIT],
        pii_summary=pii_summary,
        cv_skills=cv_skills,
        job_skills=job_skills,
        match=match_result,
        recommendations=recommendations,
        report_markdown=report_markdown,
    )

