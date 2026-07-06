"""
Test script for TradingCopilot Multi-Timeframe Analysis
"""

import sys
from pathlib import Path


# ---------------------------------------------------------------------
# Add project root to Python path
# ---------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ---------------------------------------------------------------------
# Import analyzer
# ---------------------------------------------------------------------
from tradingcopilot.analysis.multi_timeframe import analyze_symbol
from tradingcopilot.analysis.alignment import calculate_alignment
from tradingcopilot.ai.consensus import calculate_consensus

def print_timeframe(tf_name, result):
    print("=" * 70)
    print(f"{tf_name}")
    print("=" * 70)

    if isinstance(result, dict):
        for key, value in result.items():
            print(f"{key:20}: {value}")
    else:
        print(result)

    print()


def main():

    ticker = "NVDA"

    print("\n")
    print("=" * 70)
    print("TRADINGCOPILOT AI v2")
    print("MULTI-TIMEFRAME TEST")
    print("=" * 70)
    print(f"Ticker : {ticker}")
    print()

    results = analyze_symbol(ticker)

    alignment = calculate_alignment(results)

    print("\n")
    print("=" * 70)
    print("MULTI-TIMEFRAME ALIGNMENT")
    print("=" * 70)
    print(f"Alignment Score : {alignment['alignment_score']}%")
    print(f"Overall Bias    : {alignment['overall_bias']}")
    print(f"Recommendation  : {alignment['recommendation']}")

    if alignment["conflicts"]:
        print("\nConflicts:")
        for conflict in alignment["conflicts"]:
            print(f"- {conflict}")

    if not results:
        print("No results returned.")
        return

    if isinstance(results, dict):
        for timeframe, analysis in results.items():

            # Print timeframe details
            print_timeframe(timeframe, analysis)

            # -------------------------------
            # Consensus Engine
            # -------------------------------
            consensus = calculate_consensus(analysis)

            print("Consensus")
            print("-" * 40)
            print(f"Direction  : {consensus['direction']}")
            print(f"Agreement  : {consensus['agreement']}%")
            print(f"Bullish    : {consensus['bullish']}")
            print(f"Bearish    : {consensus['bearish']}")
            print(f"Neutral    : {consensus['neutral']}")
            print()
    else:
        print(results)

    print("=" * 70)
    print("Finished")
    print("=" * 70)


if __name__ == "__main__":
    main()