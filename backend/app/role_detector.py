"""Best-effort extraction of the target role title from a job description.

Pure heuristics (no model/API) so it stays privacy-safe and offline.
Returns an empty string when nothing confident is found; the frontend
keeps the user's manually typed role as the source of truth and only
falls back to this.
"""

import re

# 1) Explicit labels: "Position: X", "Job Title - X", "Posisi: X", ...
_LABELED = re.compile(
    r"(?im)^\s*(?:job\s*title|position|role|posisi|jabatan|lowongan|title)\s*[:\-]\s*(.+)$"
)

# 2) Phrasing: "looking for a X", "hiring an X", "mencari X", "membutuhkan X"
_PHRASE = re.compile(
    r"(?i)(?:looking for|seeking|hiring|we need|mencari|membutuhkan|dibutuhkan)\s+"
    r"(?:an?\s+|seorang\s+)?([A-Z][A-Za-z0-9/+&.\- ]{2,60})"
)

# Trim a trailing company / separator: "Data Analyst - CareerFit Labs" -> "Data Analyst"
_SEP = re.compile(r"\s*(?:[-–—|•@]|\bat\b|\bdi\b|\bpada\b)\s.*$", re.IGNORECASE)

# Cut off a relative clause: "Data Analyst who can ..." -> "Data Analyst"
_CLAUSE = re.compile(r"(?i)\b(?:who|that|which|to|yang|untuk)\b.*$")

# Lines/phrases that are clearly not a job title
_NOISE = re.compile(r"(?i)^(?:we are|we're|kami|perusahaan|company|about|tentang)\b")


def _clean(candidate: str) -> str:
    text = candidate.strip().strip(".,;:")
    text = _CLAUSE.sub("", text)
    text = _SEP.sub("", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _acceptable(role: str) -> bool:
    return 2 <= len(role) <= 70 and not _NOISE.match(role)


def detect_role(job_description: str) -> str:
    if not job_description:
        return ""

    # 1) explicit label wins
    match = _LABELED.search(job_description)
    if match:
        role = _clean(match.group(1))
        if _acceptable(role):
            return role

    # 2) common hiring phrasing
    match = _PHRASE.search(job_description)
    if match:
        role = _clean(match.group(1))
        if _acceptable(role):
            return role

    # 3) fallback: the first non-empty line (often the title line)
    for line in job_description.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        role = _clean(stripped)
        if _acceptable(role):
            return role
        break

    return ""
