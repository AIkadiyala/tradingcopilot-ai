# ================================================
# Weight Configuration for AI Decision Engine
# ================================================
# Adjust these values to change how much each
# indicator influences the final decision.
# Total should ideally sum to 100 for consistency.

WEIGHTS = {
    "trend": 20,
    "ema": 15,
    "market_structure": 20,
    "rsi": 10,
    "volume": 10,
    "support": 10,
    "resistance": 5,
    "patterns": 10
}

# Verify weights sum
TOTAL_WEIGHT = sum(WEIGHTS.values())
