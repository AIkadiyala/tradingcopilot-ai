# =====================================================
# Multi-Timeframe Alignment Engine
# =====================================================

TIMEFRAME_WEIGHTS = {
    "Daily": 50,
    "4 Hour": 30,
    "1 Hour": 20,
}


def normalize_verdict(verdict: str) -> str:
    verdict = str(verdict).lower()

    if "buy" in verdict:
        return "Bullish"

    if "avoid" in verdict:
        return "Bearish"

    if "wait" in verdict or "hold" in verdict:
        return "Neutral"

    return "Neutral"


def score_direction(direction: str) -> int:
    if direction == "Bullish":
        return 1
    if direction == "Bearish":
        return -1
    return 0


def calculate_alignment(mtf_results: dict) -> dict:
    """
    Reads multi-timeframe output and calculates overall alignment.
    """

    weighted_score = 0
    total_weight = 0
    details = {}

    for timeframe, data in mtf_results.items():
        weight = TIMEFRAME_WEIGHTS.get(timeframe, 0)

        verdict = data.get("verdict", "Neutral")
        trend = data.get("trend", "Neutral")
        score = data.get("score", 0)

        direction = normalize_verdict(verdict)
        direction_score = score_direction(direction)

        weighted_score += direction_score * weight
        total_weight += weight

        details[timeframe] = {
            "trend": trend,
            "verdict": verdict,
            "score": score,
            "direction": direction,
            "weight": weight,
        }

    if total_weight == 0:
        alignment_score = 0
    else:
        alignment_score = round(((weighted_score + total_weight) / (2 * total_weight)) * 100)

    if alignment_score >= 80:
        overall_bias = "Bullish"
        recommendation = "Strong Buy / Long Setup"
    elif alignment_score >= 60:
        overall_bias = "Bullish Lean"
        recommendation = "Wait for Pullback or Confirmation"
    elif alignment_score >= 40:
        overall_bias = "Mixed"
        recommendation = "Wait"
    elif alignment_score >= 20:
        overall_bias = "Bearish Lean"
        recommendation = "Avoid Longs"
    else:
        overall_bias = "Bearish"
        recommendation = "Avoid / Possible Short Bias"

    conflicts = detect_conflicts(details)

    return {
        "alignment_score": alignment_score,
        "overall_bias": overall_bias,
        "recommendation": recommendation,
        "conflicts": conflicts,
        "details": details,
    }


def detect_conflicts(details: dict) -> list:
    conflicts = []

    daily = details.get("Daily", {})
    h4 = details.get("4 Hour", {})
    h1 = details.get("1 Hour", {})

    daily_dir = daily.get("direction")
    h4_dir = h4.get("direction")
    h1_dir = h1.get("direction")

    if daily_dir == "Bearish" and h1_dir == "Bullish":
        conflicts.append("Short-term bounce against bearish daily trend")

    if daily_dir == "Bullish" and h1_dir == "Bearish":
        conflicts.append("Short-term pullback inside bullish daily trend")

    if daily_dir != h4_dir and daily_dir != "Neutral" and h4_dir != "Neutral":
        conflicts.append("Daily and 4 Hour trends disagree")

    if h4_dir != h1_dir and h4_dir != "Neutral" and h1_dir != "Neutral":
        conflicts.append("4 Hour and 1 Hour trends disagree")

    return conflicts