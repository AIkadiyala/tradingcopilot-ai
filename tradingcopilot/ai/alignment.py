"""
Alignment engine for AI decision flow.

This module is the AI-facing alignment layer. It consumes
single- or multi-timeframe decision output and returns an
alignment score, bias, and recommendations.
"""

from tradingcopilot.analysis.alignment import calculate_alignment as analysis_alignment


def calculate_alignment(results: dict) -> dict:
    """Calculate alignment using analysis alignment logic."""
    return analysis_alignment(results)
