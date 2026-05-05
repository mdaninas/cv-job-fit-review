import re
from typing import Dict, List

from .config import SKILL_CATALOG


def _alias_regex(alias: str) -> re.Pattern:
    escaped = re.escape(alias).replace(r"\ ", r"\s+")
    return re.compile(rf"(?<![A-Za-z0-9+.#-]){escaped}(?![A-Za-z0-9+.#-])", re.IGNORECASE)


def extract_skills(text: str) -> List[Dict[str, str]]:
    if not text:
        return []

    found = []
    for skill, metadata in SKILL_CATALOG.items():
        aliases = metadata.get("aliases", [])
        if any(_alias_regex(alias).search(text) for alias in aliases):
            found.append(
                {
                    "name": skill,
                    "category": metadata.get("category", "Other"),
                }
            )

    return sorted(found, key=lambda item: (item["category"], item["name"].lower()))


def skill_names(skills: List[Dict[str, str]]) -> List[str]:
    return [skill["name"] for skill in skills]

