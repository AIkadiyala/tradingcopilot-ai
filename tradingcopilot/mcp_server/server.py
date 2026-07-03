from fastmcp import FastMCP
from tradingcopilot.analysis.data import load_ohlcv
from tradingcopilot.analysis.indicators import add_indicators
from tradingcopilot.analysis.levels import find_support_resistance
from tradingcopilot.analysis.divergence import detect_rsi_divergence
from tradingcopilot.analysis.trade_setup import build_trade_setup

mcp = FastMCP("TradingCopilot AI")

@mcp.tool()
def analyze_ticker(ticker: str, period: str = "1y", interval: str = "1d") -> dict:
    """Analyze a ticker and return a structured technical trade setup."""
    df = load_ohlcv(ticker.upper(), period=period, interval=interval)
    df = add_indicators(df)
    levels = find_support_resistance(df)
    div = detect_rsi_divergence(df)
    return build_trade_setup(ticker.upper(), df, levels, div)

if __name__ == "__main__":
    mcp.run()
