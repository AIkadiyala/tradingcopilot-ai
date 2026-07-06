from tradingcopilot.indicators.base import IndicatorSignal


def analyze_ema(df) -> IndicatorSignal:
    latest = df.iloc[-1]

    price = float(latest["Close"])
    ema = float(latest["EMA21"])

    distance_pct = ((price - ema) / ema) * 100

    if price > ema:
        signal = "Bullish"
        strength = min(100, int(50 + distance_pct * 10))
        reason = "Price is above EMA21."
    elif price < ema:
        signal = "Bearish"
        strength = max(-100, int(-50 + distance_pct * 10))
        reason = "Price is below EMA21."
    else:
        signal = "Neutral"
        strength = 0
        reason = "Price is at EMA21."

    return IndicatorSignal(
        name="EMA21",
        signal=signal,
        strength=strength,
        confidence=80,
        reason=reason,
        details={
            "price": round(price, 2),
            "ema21": round(ema, 2),
            "distance_pct": round(distance_pct, 2),
        },
    )