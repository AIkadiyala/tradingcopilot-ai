"""
AI summary and explanation generation.

This module will turn model outputs into user-facing text
and summary cards for the Streamlit UI.
"""

from typing import Any, Dict, List, Tuple


def build_summary(decision: Dict[str, Any]) -> List[Tuple[str, str]]:
    """Build a structured AI summary from the decision result."""
    raise NotImplementedError
