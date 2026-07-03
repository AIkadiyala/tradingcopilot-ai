
def build_trade_setup(ticker, df, levels, divergence):
    last = df.iloc[-1]
    price = float(last["Close"])
    ema21 = float(last["EMA21"])
    rsi = float(last["RSI14"])
    macd_bull = float(last["MACD"]) > float(last["MACD_SIGNAL"])
    above_ema21 = price > ema21

    nearest_support = levels["support"][0] if levels["support"] else price * 0.97
    nearest_resistance = levels["resistance"][0] if levels["resistance"] else price * 1.04

    score = 0
    reasons = []
    if above_ema21:
        score += 25; reasons.append("Price is above EMA21")
    else:
        reasons.append("Price is below EMA21")
    if macd_bull:
        score += 20; reasons.append("MACD is above signal line")
    if rsi > 50:
        score += 15; reasons.append("RSI is above 50")
    if divergence.get("bullish"):
        score += 25; reasons.append("Bullish RSI divergence detected")
    if price > nearest_support:
        score += 10; reasons.append("Price is holding above nearby support")

    bias = "Bullish" if score >= 60 else "Neutral/Bearish"
    entry_low = nearest_support if bias == "Bullish" else None
    entry_high = price if bias == "Bullish" else None
    stop = nearest_support * 0.985 if bias == "Bullish" else None
    target1 = nearest_resistance if bias == "Bullish" else None
    risk_reward = None
    if stop and target1 and price > stop:
        risk = price - stop
        reward = target1 - price
        risk_reward = round(reward / risk, 2) if risk > 0 else None

    return {
        "ticker": ticker,
        "price": round(price, 2),
        "bias": bias,
        "confidence_score": min(score, 100),
        "entry": f"{entry_low:.2f} - {entry_high:.2f}" if entry_low else "Wait",
        "stop": round(stop, 2) if stop else "No long setup",
        "target_1": round(target1, 2) if target1 else "No target",
        "target_2": round(target1 * 1.03, 2) if target1 else "No target",
        "risk_reward": risk_reward,
        "support": [round(x, 2) for x in levels["support"]],
        "resistance": [round(x, 2) for x in levels["resistance"]],
        "rsi": round(rsi, 2),
        "above_ema21": above_ema21,
        "macd_bullish": macd_bull,
        "divergence": divergence,
        "reasons": reasons,
        "disclaimer": "Educational analysis only, not financial advice."
    }
