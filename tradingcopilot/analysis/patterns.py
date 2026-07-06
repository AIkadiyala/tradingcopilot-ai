import pandas as pd

def detect_patterns(df):

    patterns = []

    close = df["Close"]

    ema = df["EMA21"]

    # Above EMA
    if close.iloc[-1] > ema.iloc[-1]:
        patterns.append({
            "pattern": "Above EMA21",
            "bias": "Bullish",
            "confidence": 70
        })

    # Below EMA
    if close.iloc[-1] < ema.iloc[-1]:
        patterns.append({
            "pattern": "Below EMA21",
            "bias": "Bearish",
            "confidence": 70
        })

    # Higher highs
    recent = close.tail(5)

    if recent.is_monotonic_increasing:

        patterns.append({
            "pattern": "Strong Uptrend",
            "bias": "Bullish",
            "confidence": 80
        })

    # Lower lows

    if recent.is_monotonic_decreasing:

        patterns.append({
            "pattern": "Strong Downtrend",
            "bias": "Bearish",
            "confidence": 80
        })

    return patterns