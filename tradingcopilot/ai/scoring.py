# ================================================
# Scoring Engine for Individual Indicators
# ================================================
# Each function returns a score 0-max_score
# These scores are weighted and aggregated by
# the decision engine.

from .weights import WEIGHTS

def score_trend(trend: str) -> int:
    """
    Score based on market trend.
    
    Args:
        trend: "Bullish" | "Neutral" | "Bearish"
    
    Returns:
        Score (0-20)
    """
    if trend == "Bullish":
        return 20
    elif trend == "Neutral":
        return 10
    elif trend == "Bearish":
        return 0
    return 5


def score_ema(price: float, ema21: float) -> int:
    """
    Score based on price vs EMA21.
    
    Args:
        price: Current close price
        ema21: 21-period EMA value
    
    Returns:
        Score (0-15)
    """
    if price > ema21:
        return 15
    return 0


def score_rsi(rsi: float) -> tuple:
    """
    Score based on RSI level.
    Note: Oversold gets points too (potential reversal).
    
    Args:
        rsi: RSI14 value (0-100)
    
    Returns:
        Tuple of (score, signal_text)
    """
    if 50 <= rsi <= 70:
        return 10, "recovering"
    elif 40 <= rsi < 50:
        return 6, "slightly weak"
    elif 30 <= rsi < 40:
        return 4, "weak"
    elif rsi < 30:
        return 7, "oversold (reversal potential)"
    else:  # rsi > 70
        return 3, "overbought"


def score_volume(current_volume: float, avg_volume_20d: float) -> tuple:
    """
    Score based on volume vs 20-day average.
    
    Args:
        current_volume: Current bar volume
        avg_volume_20d: 20-day average volume
    
    Returns:
        Tuple of (score, signal_text)
    """
    ratio = current_volume / avg_volume_20d if avg_volume_20d > 0 else 1.0
    
    if ratio >= 1.0:
        return 10, "strong"
    elif ratio >= 0.7:
        return 6, "average"
    else:
        return 2, "weak"


def score_support(price: float, support_levels: list, resistance_levels: list) -> tuple:
    """
    Score position relative to support/resistance.
    
    Args:
        price: Current price
        support_levels: List of support levels (sorted descending)
        resistance_levels: List of resistance levels (sorted descending)
    
    Returns:
        Tuple of (score, signal_text)
    """
    if not support_levels or not resistance_levels:
        return 5, "unclear levels"
    
    nearest_support = support_levels[0]
    nearest_resistance = resistance_levels[0]
    
    distance_to_support = price - nearest_support
    distance_to_resistance = nearest_resistance - price
    
    # If closer to support (bullish)
    if distance_to_support < distance_to_resistance:
        return 10, "near strong support"
    
    # Midrange
    mid_distance = (nearest_resistance - nearest_support) / 2
    if distance_to_support < mid_distance:
        return 6, "midrange, support below"
    
    # Closer to resistance
    return 2, "near resistance"


def score_resistance(price: float, resistance_levels: list) -> int:
    """
    Score penalty for being near resistance.
    
    Args:
        price: Current price
        resistance_levels: List of resistance levels
    
    Returns:
        Score (0-5, lower is worse)
    """
    if not resistance_levels:
        return 3
    
    nearest_resistance = resistance_levels[0]
    
    # If price is far below resistance
    if price < nearest_resistance * 0.95:
        return 5
    
    # If price is within 5% of resistance
    return 0


def score_market_structure(recent_swings: list) -> tuple:
    """
    Score based on recent market structure.
    Look for higher lows and higher highs (bullish).
    
    Args:
        recent_swings: List of swing dict with 'type' and 'price'
    
    Returns:
        Tuple of (score, signal_text)
    """
    if not recent_swings or len(recent_swings) < 2:
        return 10, "insufficient data"
    
    # Count recent bullish swings (HH, HL)
    bullish_swings = sum(1 for s in recent_swings[-3:] if s.get("type") in ["HH", "HL"])
    bearish_swings = sum(1 for s in recent_swings[-3:] if s.get("type") in ["LL", "LH"])
    
    if bullish_swings > bearish_swings:
        return 20, "bullish structure"
    elif bearish_swings > bullish_swings:
        return 0, "bearish structure"
    else:
        return 10, "mixed structure"


def score_patterns(patterns: list) -> tuple:
    """
    Score based on detected patterns.
    
    Args:
        patterns: List of detected pattern dicts
    
    Returns:
        Tuple of (score, signal_text, pattern_names)
    """
    if not patterns:
        return 0, "no patterns", []
    
    pattern_scores = {
        "Bull Flag": 10,
        "Cup Handle": 10,
        "Higher Low": 8,
        "Bullish Divergence": 9,
        "Bear Flag": 0,
        "Head and Shoulders": 0,
        "Lower High": 0,
        "Bearish Divergence": 0,
    }
    
    total_score = 0
    pattern_names = []
    
    for pattern in patterns:
        pattern_name = pattern.get("pattern", "Unknown")
        pattern_names.append(pattern_name)
        pattern_bias = pattern.get("bias", "Neutral")
        
        if pattern_bias == "Bullish":
            total_score += pattern_scores.get(pattern_name, 5)
        elif pattern_bias == "Bearish":
            total_score -= pattern_scores.get(pattern_name, 5)
    
    # Clamp to max 10
    total_score = min(total_score, 10)
    total_score = max(total_score, 0)
    
    pattern_text = ", ".join(pattern_names) if pattern_names else "none"
    return total_score, pattern_text, pattern_names
