"""
Confidence scoring utilities.

This module will convert raw indicator scores into a
single confidence metric, including star and percentage
representations.
"""

from typing import Any, Dict


def calculate_confidence(score: float) -> Dict[str, Any]:
    """Return confidence metadata for a normalized score."""
    raise NotImplementedError
