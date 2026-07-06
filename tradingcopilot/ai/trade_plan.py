# ================================================
# Trade Plan Generator
# ================================================
# Automatically generates entry, stop, targets,
# and risk/reward based on current price and levels.

def generate_trade_plan(df, levels: dict, decision: dict) -> dict:
    """
    Generate trade plan based on current price and support/resistance.
    
    Args:
        df: DataFrame with OHLCV data
        levels: Dict with support/resistance levels
        decision: Result from calculate_decision()
    
    Returns:
        Dict with entry, stop, targets, risk, and risk/reward ratio
    """
    
    latest_price = df.iloc[-1]["Close"]
    support_levels = levels.get("support", [])
    resistance_levels = levels.get("resistance", [])
    
    verdict = decision["verdict"]
    score = decision["score"]
    
    # Initialize plan
    plan = {
        "entry": None,
        "stop": None,
        "target_1": None,
        "target_2": None,
        "target_3": None,
        "risk": None,
        "target_price": None,
        "risk_reward": None,
        "bias": verdict
    }
    
    # Determine if bullish or bearish bias
    is_bullish = verdict in ["Strong Buy", "Buy"]
    is_bearish = verdict in ["Avoid"]
    is_neutral = verdict in ["Hold", "Wait"]
    
    if is_bullish:
        # Bullish Setup
        plan["entry"] = round(latest_price, 2)
        
        # Stop below nearest support
        if support_levels:
            plan["stop"] = round(support_levels[0] * 0.98, 2)  # 2% below support
        else:
            plan["stop"] = round(latest_price * 0.95, 2)  # 5% below entry
        
        # Targets above resistance
        if resistance_levels:
            r1 = resistance_levels[0]
            r2 = resistance_levels[1] if len(resistance_levels) > 1 else r1 * 1.05
            r3 = resistance_levels[2] if len(resistance_levels) > 2 else r1 * 1.10
        else:
            range_val = latest_price * 0.10
            r1 = latest_price + range_val
            r2 = latest_price + range_val * 2
            r3 = latest_price + range_val * 3
        
        plan["target_1"] = round(r1, 2)
        plan["target_2"] = round(r2, 2)
        plan["target_3"] = round(r3, 2)
        plan["target_price"] = plan["target_2"]
        
    elif is_bearish:
        # Bearish Setup
        plan["entry"] = round(latest_price, 2)
        
        # Stop above nearest resistance
        if resistance_levels:
            plan["stop"] = round(resistance_levels[0] * 1.02, 2)  # 2% above resistance
        else:
            plan["stop"] = round(latest_price * 1.05, 2)  # 5% above entry
        
        # Targets below support
        if support_levels:
            s1 = support_levels[0]
            s2 = support_levels[1] if len(support_levels) > 1 else s1 * 0.95
            s3 = support_levels[2] if len(support_levels) > 2 else s1 * 0.90
        else:
            range_val = latest_price * 0.10
            s1 = latest_price - range_val
            s2 = latest_price - range_val * 2
            s3 = latest_price - range_val * 3
        
        plan["target_1"] = round(s1, 2)
        plan["target_2"] = round(s2, 2)
        plan["target_3"] = round(s3, 2)
        plan["target_price"] = plan["target_2"]
        
    else:
        # Neutral Setup - Wait
        plan["entry"] = "Wait"
        plan["stop"] = "No Setup"
        plan["target_1"] = "—"
        plan["target_2"] = "—"
        plan["target_3"] = "—"
        plan["target_price"] = None
        plan["risk_reward"] = "—"
        return plan
    
    # Calculate risk and risk/reward
    risk = abs(plan["entry"] - plan["stop"])
    plan["risk"] = round(risk, 2)
    
    target_profit = abs(plan["target_price"] - plan["entry"])
    
    if risk > 0:
        rr_ratio = target_profit / risk
        plan["risk_reward"] = f"1 : {rr_ratio:.1f}"
    else:
        plan["risk_reward"] = "—"
    
    return plan
