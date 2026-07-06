import pandas as pd

def detect_trendlines(df):
    """
    Very simple trendline detection using swing highs/lows.
    Returns trendline anchor points.
    """

    highs = []
    lows = []

    for i in range(2, len(df)-2):

        if (
            df["High"].iloc[i] > df["High"].iloc[i-1]
            and df["High"].iloc[i] > df["High"].iloc[i-2]
            and df["High"].iloc[i] > df["High"].iloc[i+1]
            and df["High"].iloc[i] > df["High"].iloc[i+2]
        ):
            highs.append((df.index[i], df["High"].iloc[i]))

        if (
            df["Low"].iloc[i] < df["Low"].iloc[i-1]
            and df["Low"].iloc[i] < df["Low"].iloc[i-2]
            and df["Low"].iloc[i] < df["Low"].iloc[i+1]
            and df["Low"].iloc[i] < df["Low"].iloc[i+2]
        ):
            lows.append((df.index[i], df["Low"].iloc[i]))

    return {
        "highs": highs,
        "lows": lows
    }