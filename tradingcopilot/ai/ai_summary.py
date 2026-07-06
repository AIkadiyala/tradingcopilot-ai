"""
AI summary generator for user-facing output.

Builds a concise summary of decision, consensus,
alignment, and confidence.
"""

from typing import Dict, List, Tuple


def build_summary(
    decision: Dict[str, any],
    consensus: Dict[str, any],
    alignment: Dict[str, any],
    confidence: Dict[str, any]
) -> List[Tuple[str, str]]:
    """Return summary lines for the dashboard."""
    summary = []

    summary.append(("Decision", decision.get("verdict", "Unknown")))
    summary.append(("Score", f"{decision.get('score', 0)}/100"))
    summary.append(("Grade", decision.get("grade", "N/A")))
    summary.append(("Confidence", confidence.get("text", "0 / 100")))
    summary.append(("Consensus", f"{consensus.get('direction', 'Neutral')} ({consensus.get('agreement', 0)}%)"))
    summary.append(("Alignment", f"{alignment.get('overall_bias', 'Neutral')} ({alignment.get('alignment_score', 0)}%)"))

    if alignment.get("conflicts"):
        summary.append(("Conflicts", ", ".join(alignment["conflicts"])))

    return summary
