from typing import Dict, List

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_text_similarity(cv_text: str, job_description: str) -> float:
    if not cv_text.strip() or not job_description.strip():
        return 0.0

    try:
        vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=5000)
        matrix = vectorizer.fit_transform([cv_text, job_description])
        return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])
    except ValueError:
        return 0.0


def build_match_result(cv_text: str, job_description: str, cv_skills: List[str], job_skills: List[str]) -> Dict[str, object]:
    cv_skill_set = set(cv_skills)
    job_skill_set = set(job_skills)
    matched_skills = sorted(cv_skill_set.intersection(job_skill_set))
    missing_skills = sorted(job_skill_set.difference(cv_skill_set))

    text_similarity = calculate_text_similarity(cv_text, job_description)
    skill_coverage = len(matched_skills) / len(job_skill_set) if job_skill_set else 0.0

    if job_skill_set:
        overall_score = (text_similarity * 0.7) + (skill_coverage * 0.3)
    else:
        overall_score = text_similarity

    return {
        "overall_score": round(overall_score * 100, 1),
        "text_similarity_score": round(text_similarity * 100, 1),
        "skill_coverage_score": round(skill_coverage * 100, 1),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "explanation": "Skor dihitung dari kecocokan teks dan cakupan skill yang ditemukan.",
    }
