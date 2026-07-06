# ================================================
# AI Decision Engine
# ================================================
# Aggregates all indicator scores into a single
# trading decision with confidence and grade.

from .weights import WEIGHTS
from .scoring import (
    score_trend,
    score_ema,
    score_rsi,
    score_volume,
    score_support,
    score_resistance,
    score_market_structure,
    score_patterns
)

  

def generate_decision(
    df,
    levels: dict,
    market: dict,
    patterns: list,
    ticker: str = ""
) -> dict:
    """
    Calculate AI decision based on all indicators.
    
    Args:
        df: DataFrame with OHLCV and indicator data
        ticker: Stock ticker
        levels: Dict with support/resistance levels
        market: Dict with market structure data
        patterns: List of detected patterns
    
    Returns:
        Dict with decision, score, grade, confidence, and detailed breakdown
    """
    
    # Get latest values
    latest_price = df.iloc[-1]["Close"]
    latest_ema21 = df.iloc[-1]["EMA21"]
    latest_rsi = df.iloc[-1].get("RSI14", df.iloc[-1].get("RSI", 50))
    latest_volume = df.iloc[-1]["Volume"]
    avg_volume_20d = df["Volume"].tail(20).mean()
    
    trend = market.get("trend", "Neutral")
    recent_swings = market.get("recent_structure", [])
    support_levels = levels.get("support", [])
    resistance_levels = levels.get("resistance", [])
    
    # Score each indicator
    trend_score = score_trend(trend)
    
    ema_score = score_ema(latest_price, latest_ema21)
    
    rsi_score, rsi_signal = score_rsi(latest_rsi)
    
    volume_score, volume_signal = score_volume(latest_volume, avg_volume_20d)
    
    support_score, support_signal = score_support(
        latest_price,
        support_levels,
        resistance_levels
    )
    
    resistance_score = score_resistance(latest_price, resistance_levels)
    
    market_struct_score, market_struct_signal = score_market_structure(recent_swings)
    
    pattern_score, pattern_signal, pattern_names = score_patterns(patterns)
    
    # Aggregate weighted score
    total_score = (
        trend_score * (WEIGHTS["trend"] / 20) +
        ema_score * (WEIGHTS["ema"] / 15) +
        rsi_score * (WEIGHTS["rsi"] / 10) +
        volume_score * (WEIGHTS["volume"] / 10) +
        support_score * (WEIGHTS["support"] / 10) +
        resistance_score * (WEIGHTS["resistance"] / 5) +
        market_struct_score * (WEIGHTS["market_structure"] / 20) +
        pattern_score * (WEIGHTS["patterns"] / 10)
    )
    
    # Clamp score to 0-100
    total_score = max(0, min(total_score, 100))
    
    # Determine verdict
    if total_score >= 85:
        verdict = "Strong Buy"
        verdict_text = "[BULL]"
    elif total_score >= 70:
        verdict = "Buy"
        verdict_text = "[BULL]"
    elif total_score >= 55:
        verdict = "Hold"
        verdict_text = "[NEUT]"
    elif total_score >= 40:
        verdict = "Wait"
        verdict_text = "[NEUT]"
    else:
        verdict = "Avoid"
        verdict_text = "[BEAR]"
    
    # Calculate confidence (stars)
    stars = round(total_score / 20)
    star_display = "*" * stars + "-" * (5 - stars)
    
    # Calculate grade
    if total_score >= 95:
        grade = "A+"
    elif total_score >= 90:
        grade = "A"
    elif total_score >= 85:
        grade = "A-"
    elif total_score >= 80:
        grade = "B+"
    elif total_score >= 75:
        grade = "B"
    elif total_score >= 70:
        grade = "B-"
    elif total_score >= 60:
        grade = "C"
    else:
        grade = "D"
    
    return {
        "score": round(total_score),
        "verdict": verdict,
        "verdict_text": verdict_text,
        "stars": star_display,
        "grade": grade,
        "confidence": round(total_score),
        "breakdown": {
            "trend": {
                "score": trend_score,
                "max": 20,
                "weight": WEIGHTS["trend"],
                "signal": trend
            },
            "ema": {
                "score": ema_score,
                "max": 15,
                "weight": WEIGHTS["ema"],
                "signal": "above" if latest_price > latest_ema21 else "below"
            },
            "rsi": {
                "score": rsi_score,
                "max": 10,
                "weight": WEIGHTS["rsi"],
                "signal": rsi_signal,
                "value": round(latest_rsi, 1)
            },
            "volume": {
                "score": volume_score,
                "max": 10,
                "weight": WEIGHTS["volume"],
                "signal": volume_signal
            },
            "support": {
                "score": support_score,
                "max": 10,
                "weight": WEIGHTS["support"],
                "signal": support_signal
            },
            "resistance": {
                "score": resistance_score,
                "max": 5,
                "weight": WEIGHTS["resistance"],
                "signal": "overhead" if latest_price > resistance_levels[0] * 0.95 else "clear"
            },
            "market_structure": {
                "score": market_struct_score,
                "max": 20,
                "weight": WEIGHTS["market_structure"],
                "signal": market_struct_signal
            },
            "patterns": {
                "score": pattern_score,
                "max": 10,
                "weight": WEIGHTS["patterns"],
                "signal": pattern_signal,
                "names": pattern_names
            }
        }
    }


def generate_explanation(decision: dict) -> list:
    """
    Generate dynamic explanation from decision breakdown.
    
    Args:
        decision: Result from calculate_decision()
    
    Returns:
        List of explanation lines with checkmarks or warnings
    """
    explanation = []
    breakdown = decision["breakdown"]
    
    # Trend
    if breakdown["trend"]["signal"] == "Bullish":
        explanation.append(("[OK]", f"Trend is {breakdown['trend']['signal']}"))
    elif breakdown["trend"]["signal"] == "Bearish":
        explanation.append(("[WARN]", f"Trend is {breakdown['trend']['signal']}"))
    else:
        explanation.append(("[INFO]", f"Trend is {breakdown['trend']['signal']}"))
    
    # EMA
    if breakdown["ema"]["score"] > 0:
        explanation.append(("[OK]", f"Price {breakdown['ema']['signal']} EMA21"))
    else:
        explanation.append(("[WARN]", f"Price {breakdown['ema']['signal']} EMA21"))
    
    # RSI
    if breakdown["rsi"]["score"] >= 6:
        explanation.append(("[OK]", f"RSI {breakdown['rsi']['signal']} ({breakdown['rsi']['value']})"))
    else:
        explanation.append(("[WARN]", f"RSI {breakdown['rsi']['signal']} ({breakdown['rsi']['value']})"))
    
    # Volume
    if breakdown["volume"]["score"] >= 6:
        explanation.append(("[OK]", f"Volume {breakdown['volume']['signal']}"))
    else:
        explanation.append(("[WARN]", f"Volume {breakdown['volume']['signal']}"))
    
    # Support
    if breakdown["support"]["score"] >= 6:
        explanation.append(("[OK]", f"Support: {breakdown['support']['signal']}"))
    else:
        explanation.append(("[WARN]", f"Support: {breakdown['support']['signal']}"))
    
    # Resistance
    if breakdown["resistance"]["score"] > 0:
        explanation.append(("[OK]", "Resistance clear"))
    else:
        explanation.append(("[WARN]", "Resistance overhead"))
    
    # Market Structure
    if "bullish" in breakdown["market_structure"]["signal"].lower():
        explanation.append(("[OK]", f"Market structure {breakdown['market_structure']['signal']}"))
    elif "bearish" in breakdown["market_structure"]["signal"].lower():
        explanation.append(("[WARN]", f"Market structure {breakdown['market_structure']['signal']}"))
    else:
        explanation.append(("[INFO]", f"Market structure {breakdown['market_structure']['signal']}"))
    
    # Patterns
    if breakdown["patterns"]["score"] > 0 and breakdown["patterns"]["names"]:
        pat_names = ", ".join(breakdown["patterns"]["names"])
        explanation.append(("[OK]", f"Pattern detected: {pat_names}"))
    elif breakdown["patterns"]["score"] < 0:
        explanation.append(("[WARN]", f"Negative pattern: {breakdown['patterns']['signal']}"))
    
    return explanation

# =====================================================
# Backward Compatibility
# =====================================================

calculate_decision = generate_decision
