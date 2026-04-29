from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DiagnosisCandidate:
    name: str
    score: int
    matched_signals: list[str]
    recommended_checks: list[str]


_KNOWLEDGE_BASE = [
    {
        "name": "Rice blast",
        "crops": {"rice", "paddy"},
        "signals": {"spindle", "lesion", "humid", "rainfall", "neck", "blast"},
        "checks": [
            "Inspect whether leaf spots have gray centers and brown margins.",
            "Check recent humidity, dense canopy, and nitrogen surplus records.",
            "Confirm with local plant protection guidance before fungicide use.",
        ],
    },
    {
        "name": "Wheat stripe rust",
        "crops": {"wheat"},
        "signals": {"yellow", "stripe", "rust", "powder", "cool", "dew"},
        "checks": [
            "Look for yellow-orange pustules arranged in stripes on leaves.",
            "Check whether the variety is susceptible in local extension bulletins.",
            "Scout lower and upper leaves to estimate field spread.",
        ],
    },
    {
        "name": "Maize nitrogen deficiency",
        "crops": {"maize", "corn"},
        "signals": {"v-shaped", "yellowing", "leaf", "tip", "nitrogen", "older"},
        "checks": [
            "Look for V-shaped chlorosis from the tip of older leaves.",
            "Compare symptoms with soil nitrate and recent leaching risk.",
            "Avoid over-correction without yield stage and rainfall context.",
        ],
    },
    {
        "name": "Cotton aphid pressure",
        "crops": {"cotton"},
        "signals": {"aphid", "honeydew", "curling", "tender", "shoot", "sticky"},
        "checks": [
            "Inspect leaf undersides and tender shoots for aphid colonies.",
            "Record natural enemy activity before choosing control measures.",
            "Check economic thresholds from local extension guidance.",
        ],
    },
]


def diagnose_pest_or_disease(
    *,
    crop: str,
    symptoms: str,
    field_context: str = "",
    top_k: int = 3,
) -> list[DiagnosisCandidate]:
    text = f"{crop} {symptoms} {field_context}".lower()
    crop_normalized = crop.lower().strip()
    candidates: list[DiagnosisCandidate] = []

    for item in _KNOWLEDGE_BASE:
        matched = sorted(signal for signal in item["signals"] if signal in text)
        crop_bonus = 2 if crop_normalized in item["crops"] else 0
        score = crop_bonus + len(matched)
        if score > 0:
            candidates.append(
                DiagnosisCandidate(
                    name=str(item["name"]),
                    score=score,
                    matched_signals=matched,
                    recommended_checks=list(item["checks"]),
                )
            )

    candidates.sort(key=lambda candidate: candidate.score, reverse=True)
    return candidates[:top_k]
