def calculate_consensus(decision: dict) -> dict:
    """
    Calculate indicator agreement percentage.
    """

    breakdown = decision["breakdown"]

    bullish = 0
    bearish = 0
    neutral = 0

    for item in breakdown.values():

        signal = str(item["signal"]).lower()

        if any(
            word in signal
            for word in [
                "bull",
                "above",
                "strong",
                "support",
                "recovery"
            ]
        ):
            bullish += 1

        elif any(
            word in signal
            for word in [
                "bear",
                "below",
                "weak",
                "overhead"
            ]
        ):
            bearish += 1

        else:
            neutral += 1

    total = bullish + bearish + neutral

    agreement = round(
        max(bullish, bearish) / total * 100
    )

    direction = (
        "Bullish"
        if bullish >= bearish
        else "Bearish"
    )

    return {
        "bullish": bullish,
        "bearish": bearish,
        "neutral": neutral,
        "agreement": agreement,
        "direction": direction,
    }