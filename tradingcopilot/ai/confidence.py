"""
Confidence engine for AI decision flow.

This module calculates confidence after consensus and
alignment are available.
"""

from typing import Dict


def calculate_confidence(decision: dict, consensus: dict, alignment: dict) -> dict:
    """Return confidence metadata based on decision, consensus, and alignment."""
    base_score = decision.get("confidence", 0)
    agreement = consensus.get("agreement", 50)
    alignment_score = alignment.get("alignment_score", 50)

    confidence_score = round((base_score * 0.55) + (agreement * 0.25) + (alignment_score * 0.20))
    confidence_score = max(0, min(confidence_score, 100))

    stars = round(confidence_score / 20)
    star_display = "*" * stars + "-" * (5 - stars)

    return {
    "confidence": confidence_score,
    "score": confidence_score,
    "stars": star_display,
    "text": f"{confidence_score} / 100",
    "agreement": agreement,
    "alignment_score": alignment_score,
}
