from tradingcopilot.indicators.weights import INDICATOR_WEIGHTS
from tradingcopilot.indicators.ema import analyze_ema
from tradingcopilot.indicators.rsi import analyze_rsi
from tradingcopilot.indicators.trend import analyze_trend


def run_signal_engine(df, market: dict) -> dict:
    signals = [
        analyze_trend(market),
        analyze_ema(df),
        analyze_rsi(df),
    ]

    weighted_score = 0

    for signal in signals:
        weight = INDICATOR_WEIGHTS.get(signal.name, 0)
        weighted_score += signal.strength * weight

    score = int(round(weighted_score))

    if score >= 70:
        verdict = "Strong Buy"
    elif score >= 40:
        verdict = "Buy"
    elif score >= 10:
        verdict = "Hold"
    elif score > -30:
        verdict = "Wait"
    else:
        verdict = "Avoid"

    avg_confidence = int(
        sum(s.confidence for s in signals) / len(signals)
    )

    return {
        "score": score,
        "verdict": verdict,
        "confidence": avg_confidence,
        "signals": [s.to_dict() for s in signals],
    }