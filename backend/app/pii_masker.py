import re
from typing import Dict, Tuple


PII_PATTERNS = {
    "email": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE),
    "phone": re.compile(
        r"(?<!\w)(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?)?\d{3,4}[\s.-]?\d{3,4}(?!\w)"
    ),
    "linkedin": re.compile(r"\b(?:https?://)?(?:www\.)?linkedin\.com/[^\s,;]+", re.IGNORECASE),
    "github": re.compile(r"\b(?:https?://)?(?:www\.)?github\.com/[^\s,;]+", re.IGNORECASE),
    "website": re.compile(r"\bhttps?://(?!linkedin\.com|www\.linkedin\.com|github\.com|www\.github\.com)[^\s,;]+", re.IGNORECASE),
    "address_line": re.compile(
        r"(?im)^\s*(?:alamat|address|domicile|domisili)\s*[:\-].+$"
    ),
    "national_id": re.compile(r"\b(?:NIK|KTP|ID No\.?|National ID)\s*[:\-]?\s*\d{12,20}\b", re.IGNORECASE),
}


MASK_LABELS = {
    "email": "[EMAIL MASKED]",
    "phone": "[PHONE MASKED]",
    "linkedin": "[LINKEDIN MASKED]",
    "github": "[GITHUB MASKED]",
    "website": "[URL MASKED]",
    "address_line": "[ADDRESS MASKED]",
    "national_id": "[ID MASKED]",
}


def _mask_pattern(text: str, pattern: re.Pattern, label: str) -> Tuple[str, int]:
    matches = pattern.findall(text)
    masked_text = pattern.sub(label, text)
    return masked_text, len(matches)


def mask_pii(text: str) -> Tuple[str, Dict[str, int]]:
    masked_text = text
    summary: Dict[str, int] = {}

    for pii_type, pattern in PII_PATTERNS.items():
        masked_text, count = _mask_pattern(masked_text, pattern, MASK_LABELS[pii_type])
        summary[pii_type] = count

    masked_text = re.sub(r"\n{3,}", "\n\n", masked_text).strip()
    return masked_text, summary

