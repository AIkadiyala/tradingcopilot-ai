import numpy as np


def _cluster(values, tolerance):
    values = sorted([float(v) for v in values])
    clusters = []
    for v in values:
        if not clusters or abs(v - clusters[-1][-1]) > tolerance:
            clusters.append([v])
        else:
            clusters[-1].append(v)
    return [sum(c) / len(c) for c in clusters]


def find_support_resistance(df, lookback=120, pivot_window=3):
    d = df.tail(lookback)
    highs, lows = [], []
    for i in range(pivot_window, len(d) - pivot_window):
        window = d.iloc[i-pivot_window:i+pivot_window+1]
        if d["High"].iloc[i] == window["High"].max():
            highs.append(d["High"].iloc[i])
        if d["Low"].iloc[i] == window["Low"].min():
            lows.append(d["Low"].iloc[i])
    last = float(d["Close"].iloc[-1])
    tol = max(last * 0.006, 0.25)
    supports = [x for x in _cluster(lows, tol) if x < last]
    resistances = [x for x in _cluster(highs, tol) if x > last]
    supports = sorted(supports, reverse=True)[:5]
    resistances = sorted(resistances)[:5]
    return {"support": supports, "resistance": resistances}
