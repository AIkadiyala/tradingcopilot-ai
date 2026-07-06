"""
Shared visual status utilities for TradingCopilot UI.

Provides small helpers for deriving risk labels, colors, icons,
and shared UI text so every dashboard component uses the same
visual language.
"""

# ==========================================================
# Risk Configuration
# ==========================================================

RISK_THRESHOLDS = {
    "low": 75,
    "medium": 50,
}

RISK_EMOJI = {
    "Low": "🟢",
    "Medium": "🟠",
    "High": "🔴",
}

# ==========================================================
# Trend Icons
# ==========================================================

TREND_ICON = {
    "up": "🟢",
    "down": "🔴",
    "neutral": "🟡",
    "unknown": "⚪",
}

# ==========================================================
# Verdict Icons
# ==========================================================

VERDICT_ICON = {
    "Strong Buy": "🟢",
    "Buy": "🟢",
    "Hold": "🟡",
    "Wait": "🟠",
    "Avoid": "🔴",
    "Sell": "🔴",
}

# ==========================================================
# Risk Helpers
# ==========================================================

def risk_from_confidence(confidence: float) -> str:
    """
    Convert AI confidence into a risk label.
    """

    try:
        confidence = float(confidence)
    except Exception:
        return "High"

    if confidence >= RISK_THRESHOLDS["low"]:
        return "Low"

    if confidence >= RISK_THRESHOLDS["medium"]:
        return "Medium"

    return "High"


def risk_emoji(risk_label: str) -> str:
    """
    Return emoji for risk label.
    """

    return RISK_EMOJI.get(risk_label, "🔴")


# ==========================================================
# Trend Helpers
# ==========================================================

def trend_icon(trend_text: str) -> str:
    """
    Return icon for market trend.
    """

    if not trend_text:
        return TREND_ICON["unknown"]

    trend = trend_text.lower()

    if "bull" in trend or "up" in trend:
        return TREND_ICON["up"]

    if "bear" in trend or "down" in trend:
        return TREND_ICON["down"]

    if "neutral" in trend or "sideways" in trend:
        return TREND_ICON["neutral"]

    return TREND_ICON["unknown"]


# ==========================================================
# Verdict Helpers
# ==========================================================

def verdict_icon(verdict: str) -> str:
    """
    Return emoji for AI verdict.
    """

    if not verdict:
        return "⚪"

    return VERDICT_ICON.get(verdict, "⚪")


# ==========================================================
# Consensus Helpers
# ==========================================================

def consensus_text(consensus: dict) -> str:
    """
    Format consensus text.
    """

    direction = consensus.get("direction", "--")
    agreement = consensus.get("agreement", 0)

    return f"{direction} ({agreement}%)"