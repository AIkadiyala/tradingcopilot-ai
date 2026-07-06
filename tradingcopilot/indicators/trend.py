from tradingcopilot.indicators.base import IndicatorSignal


def analyze_trend(market: dict) -> IndicatorSignal:
    trend = market.get("trend", "Neutral")
    swings = market.get("recent_structure", [])

    hh = sum(1 for s in swings if s.get("type") == "HH")
    hl = sum(1 for s in swings if s.get("type") == "HL")
    lh = sum(1 for s in swings if s.get("type") == "LH")
    ll = sum(1 for s in swings if s.get("type") == "LL")

    bullish_count = hh + hl
    bearish_count = lh + ll

    if "Bullish" in trend or bullish_count > bearish_count:
        signal = "Bullish"
        strength = 75
        reason = "Market structure favors higher highs and higher lows."
    elif "Bearish" in trend or bearish_count > bullish_count:
        signal = "Bearish"
        strength = -75
        reason = "Market structure favors lower highs and lower lows."
    else:
        signal = "Neutral"
        strength = 0
        reason = "Market structure is mixed."

    return IndicatorSignal(
        name="Trend",
        signal=signal,
        strength=strength,
        confidence=85,
        reason=reason,
        details={
            "trend": trend,
            "HH": hh,
            "HL": hl,
            "LH": lh,
            "LL": ll,
        },
    )