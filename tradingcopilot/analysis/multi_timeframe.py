import pandas as pd

from tradingcopilot.analysis.data import load_ohlcv
from tradingcopilot.analysis.indicators import add_indicators
from tradingcopilot.analysis.levels import find_support_resistance
from tradingcopilot.analysis.market_structure import classify_market_structure
from tradingcopilot.analysis.patterns import detect_patterns
from tradingcopilot.ai.decision_engine import generate_decision


TIMEFRAMES = {
    "Daily": {"period": "1y", "interval": "1d", "aggregate": None},
    "4 Hour": {"period": "6mo", "interval": "1h", "aggregate": "4h"},
    "1 Hour": {"period": "1mo", "interval": "1h", "aggregate": None},
}


def aggregate_to_4h(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert 1-hour candles into 4-hour candles.
    """
    if df.empty:
        return df

    agg = df.resample("4h").agg(
        {
            "Open": "first",
            "High": "max",
            "Low": "min",
            "Close": "last",
            "Volume": "sum",
        }
    )

    agg = agg.dropna()

    return agg


def clean_recent_structure(market: dict) -> list:
    """
    Remove large dataframe from market output and keep only recent swings.
    """
    recent = market.get("recent_structure", [])

    cleaned = []

    for swing in recent:
        cleaned.append(
            {
                "date": str(swing.get("date")),
                "type": swing.get("type"),
                "price": round(float(swing.get("price", 0)), 2),
            }
        )

    return cleaned


def analyze_timeframe(symbol: str, period: str, interval: str, aggregate: str = None) -> dict:
    """
    Analyze one timeframe.
    """
    df = load_ohlcv(
        symbol,
        period=period,
        interval=interval,
    )

    if aggregate == "4h":
        df = aggregate_to_4h(df)

    df = add_indicators(df)

    levels = find_support_resistance(df)
    market = classify_market_structure(df)
    patterns = detect_patterns(df)

    decision = generate_decision(
        df=df,
        levels=levels,
        market=market,
        patterns=patterns,
    )

    latest_price = round(float(df.iloc[-1]["Close"]), 2)

    return {
        "symbol": symbol,
        "price": latest_price,
        "trend": market.get("trend", "Unknown"),
        "score": decision.get("score"),
        "grade": decision.get("grade"),
        "verdict": decision.get("verdict"),
        "confidence": decision.get("confidence"),
        "stars": decision.get("stars"),
        "patterns": patterns,
        "recent_structure": clean_recent_structure(market),
        "support": levels.get("support", [])[:3],
        "resistance": levels.get("resistance", [])[:3],
        "breakdown": decision.get("breakdown", {}),
    }


def analyze_symbol(symbol: str) -> dict:
    """
    Analyze symbol across multiple timeframes.
    """
    results = {}

    for timeframe, config in TIMEFRAMES.items():
        results[timeframe] = analyze_timeframe(
            symbol=symbol,
            period=config["period"],
            interval=config["interval"],
            aggregate=config["aggregate"],
        )

    return results