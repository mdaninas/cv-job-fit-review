from datetime import datetime, timezone
from typing import Dict, List

from .config import MASKED_PREVIEW_LIMIT, SKILL_CATALOG


def build_learning_path(missing_skills: List[str]) -> List[Dict[str, object]]:
    recommendations = []

    for skill in missing_skills[:8]:
        metadata = SKILL_CATALOG.get(skill, {})
        recommendations.append(
            {
                "skill": skill,
                "category": metadata.get("category", "Other"),
                "steps": metadata.get(
                    "learning",
                    [
                        f"Pelajari konsep dasar {skill}.",
                        f"Buat mini project yang memakai {skill}.",
                        f"Tambahkan bukti project {skill} ke CV atau portfolio.",
                    ],
                ),
            }
        )

    if not recommendations:
        recommendations.append(
            {
                "skill": "Portfolio refinement",
                "category": "Career",
                "steps": [
                    "Pertahankan skill yang sudah relevan dengan job description.",
                    "Tambahkan bukti impact, angka, atau konteks project di CV.",
                    "Sesuaikan ringkasan CV dengan role yang dilamar.",
                ],
            }
        )

    return recommendations


def generate_markdown_report(
    filename: str,
    masked_cv_text: str,
    pii_summary: Dict[str, int],
    cv_skills: List[Dict[str, str]],
    job_skills: List[Dict[str, str]],
    match_result: Dict[str, object],
    recommendations: List[Dict[str, object]],
) -> str:
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    def list_or_dash(items: List[str]) -> str:
        if not items:
            return "- Tidak ada yang terdeteksi."
        return "\n".join(f"- {item}" for item in items)

    cv_skill_names = [skill["name"] for skill in cv_skills]
    job_skill_names = [skill["name"] for skill in job_skills]
    pii_lines = [f"- {key}: {value}" for key, value in pii_summary.items() if value]
    if not pii_lines:
        pii_lines = ["- Tidak ada data kontak umum yang terdeteksi."]

    recommendation_lines = []
    for item in recommendations:
        recommendation_lines.append(f"### {item['skill']} ({item['category']})")
        recommendation_lines.extend(f"- {step}" for step in item["steps"])
        recommendation_lines.append("")

    preview = masked_cv_text[:MASKED_PREVIEW_LIMIT]
    if len(masked_cv_text) > MASKED_PREVIEW_LIMIT:
        preview += "\n\n[Preview dipotong untuk menjaga report tetap ringkas.]"

    return f"""# Laporan CareerFit

Dibuat: {generated_at}
File: {filename}

## Catatan

CV diproses untuk review ini dan tidak disimpan permanen. Preview di bawah memakai teks yang sudah disamarkan.

## Ringkasan

- Skor keseluruhan: {match_result['overall_score']}%
- Kecocokan teks: {match_result['text_similarity_score']}%
- Cakupan skill: {match_result['skill_coverage_score']}%

{match_result['explanation']}

## Skill Cocok

{list_or_dash(match_result['matched_skills'])}

## Skill Gap

{list_or_dash(match_result['missing_skills'])}

## Skill di CV

{list_or_dash(cv_skill_names)}

## Skill di Lowongan

{list_or_dash(job_skill_names)}

## Data Disamarkan

{chr(10).join(pii_lines)}

## Rencana Belajar

{chr(10).join(recommendation_lines).strip()}

## Preview CV Disamarkan

```text
{preview}
```
"""
