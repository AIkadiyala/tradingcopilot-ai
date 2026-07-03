
def _pivot_lows(series, window=3):
    pivots = []
    for i in range(window, len(series) - window):
        w = series.iloc[i-window:i+window+1]
        if series.iloc[i] == w.min():
            pivots.append((i, float(series.iloc[i])))
    return pivots


def detect_rsi_divergence(df):
    lows = _pivot_lows(df["Low"].tail(120).reset_index(drop=True))
    rsi = df["RSI14"].tail(120).reset_index(drop=True)
    if len(lows) < 2:
        return {"bullish": False, "reason": "Not enough pivot lows."}
    a, b = lows[-2], lows[-1]
    price_lower_low = b[1] < a[1]
    rsi_higher_low = float(rsi.iloc[b[0]]) > float(rsi.iloc[a[0]])
    return {
        "bullish": bool(price_lower_low and rsi_higher_low),
        "previous_low": a[1],
        "current_low": b[1],
        "previous_rsi": round(float(rsi.iloc[a[0]]), 2),
        "current_rsi": round(float(rsi.iloc[b[0]]), 2),
        "reason": "Price made lower low while RSI made higher low." if price_lower_low and rsi_higher_low else "No clean bullish RSI divergence."
    }
