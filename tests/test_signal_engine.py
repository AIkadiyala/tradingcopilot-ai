import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from tradingcopilot.analysis.data import load_ohlcv
from tradingcopilot.analysis.indicators import add_indicators
from tradingcopilot.analysis.market_structure import classify_market_structure
from tradingcopilot.indicators.signal_engine import run_signal_engine


def test_signal_engine_runs():
    df = load_ohlcv("NVDA", period="6mo", interval="1d")
    df = add_indicators(df)
    market = classify_market_structure(df)

    result = run_signal_engine(df, market)

    assert "score" in result
    assert "verdict" in result
    assert "confidence" in result
    assert "signals" in result
    assert len(result["signals"]) > 0