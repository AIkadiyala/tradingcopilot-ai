from __future__ import annotations

import pandas as pd


def find_swing_points(df: pd.DataFrame, lookback: int = 3) -> pd.DataFrame:
    """
    Detect swing highs and swing lows.

    Swing High = current high is highest compared to nearby candles.
    Swing Low  = current low is lowest compared to nearby candles.
    """
    data = df.copy()
    data["swing_high"] = False
    data["swing_low"] = False

    for i in range(lookback, len(data) - lookback):
        current_high = data["High"].iloc[i]
        current_low = data["Low"].iloc[i]

        left_highs = data["High"].iloc[i - lookback:i]
        right_highs = data["High"].iloc[i + 1:i + lookback + 1]

        left_lows = data["Low"].iloc[i - lookback:i]
        right_lows = data["Low"].iloc[i + 1:i + lookback + 1]

        if current_high > left_highs.max() and current_high > right_highs.max():
            data.loc[data.index[i], "swing_high"] = True

        if current_low < left_lows.min() and current_low < right_lows.min():
            data.loc[data.index[i], "swing_low"] = True

    return data


def classify_market_structure(df: pd.DataFrame, lookback: int = 3) -> dict:
    """
    Classify market structure using swing highs and swing lows.
    """
    data = find_swing_points(df, lookback)

    swing_highs = data[data["swing_high"]]
    swing_lows = data[data["swing_low"]]

    labels = []

    previous_high = None
    previous_low = None

    for idx, row in data.iterrows():
        if row["swing_high"]:
            if previous_high is None:
                label = "SH"
            elif row["High"] > previous_high:
                label = "HH"
            else:
                label = "LH"

            labels.append(
                {
                    "date": idx,
                    "type": label,
                    "price": float(row["High"]),
                }
            )
            previous_high = row["High"]

        if row["swing_low"]:
            if previous_low is None:
                label = "SL"
            elif row["Low"] > previous_low:
                label = "HL"
            else:
                label = "LL"

            labels.append(
                {
                    "date": idx,
                    "type": label,
                    "price": float(row["Low"]),
                }
            )
            previous_low = row["Low"]

    recent_labels = labels[-6:]

    bullish_count = sum(1 for item in recent_labels if item["type"] in ["HH", "HL"])
    bearish_count = sum(1 for item in recent_labels if item["type"] in ["LH", "LL"])

    if bullish_count >= 4:
        trend = "Bullish"
    elif bearish_count >= 4:
        trend = "Bearish"
    else:
        trend = "Sideways/Neutral"

    return {
        "trend": trend,
        "swing_high_count": int(len(swing_highs)),
        "swing_low_count": int(len(swing_lows)),
        "recent_structure": recent_labels,
        "data": data,
    }