from tradingcopilot.indicators.base import IndicatorSignal


def analyze_rsi(df) -> IndicatorSignal:
    latest = df.iloc[-1]

    rsi = float(latest.get("RSI14", latest.get("RSI", 50)))

    if rsi >= 70:
        signal = "Bearish"
        strength = -40
        reason = "RSI is overbought."
    elif rsi >= 55:
        signal = "Bullish"
        strength = 55
        reason = "RSI is bullish above 55."
    elif rsi >= 45:
        signal = "Neutral"
        strength = 0
        reason = "RSI is neutral."
    elif rsi >= 30:
        signal = "Bearish"
        strength = -45
        reason = "RSI is weak below 45."
    else:
        signal = "Neutral"
        strength = 20
        reason = "RSI is oversold and may bounce."

    return IndicatorSignal(
        name="RSI",
        signal=signal,
        strength=strength,
        confidence=75,
        reason=reason,
        details={
            "rsi": round(rsi, 2),
        },
    )