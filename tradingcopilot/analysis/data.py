import yfinance as yf


def load_ohlcv(ticker: str, period: str = "1y", interval: str = "1d"):
    df = yf.download(ticker, period=period, interval=interval, auto_adjust=False, progress=False)
    if df.empty:
        raise ValueError(f"No data returned for {ticker}. Check ticker, period, or interval.")
    if isinstance(df.columns, type(df.columns)) and hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
        df.columns = [c[0] for c in df.columns]
    return df.dropna()
