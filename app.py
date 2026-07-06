import streamlit as st

# ==========================================================
# Analysis
# ==========================================================

from tradingcopilot.analysis.data import load_ohlcv
from tradingcopilot.analysis.indicators import add_indicators
from tradingcopilot.analysis.levels import find_support_resistance
from tradingcopilot.analysis.divergence import detect_rsi_divergence
from tradingcopilot.analysis.market_structure import classify_market_structure
from tradingcopilot.analysis.trendlines import detect_trendlines
from tradingcopilot.analysis.patterns import detect_patterns

# ==========================================================
# Indicator Engine
# ==========================================================

from tradingcopilot.indicators.signal_engine import run_signal_engine

# ==========================================================
# AI Engine
# ==========================================================

from tradingcopilot.ai.decision_engine import (
    generate_decision,
    generate_explanation,
)

from tradingcopilot.ai.consensus import calculate_consensus
from tradingcopilot.ai.alignment import calculate_alignment
from tradingcopilot.ai.confidence import calculate_confidence
from tradingcopilot.ai.ai_summary import build_summary
from tradingcopilot.ai.trade_plan import generate_trade_plan

# ==========================================================
# UI
# ==========================================================

from tradingcopilot.ui.indicator_engine import render_indicator_engine

from tradingcopilot.ui import (
    render_command_center,
    render_multi_timeframe,
    render_summary,
    render_trade_plan,
    render_chart,
    render_patterns,
    render_market_structure,
    render_ai_analysis,
)

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="TradingCopilot AI v2",
    layout="wide",
)

st.title("TRADINGCOPILOT AI v2")
st.caption("Institutional AI Trading Assistant")

# ==========================================================
# User Inputs
# ==========================================================

col1, col2, col3 = st.columns(3)

with col1:
    ticker = st.text_input(
        "Ticker",
        "NVDA"
    ).upper()

with col2:
    period = st.selectbox(
        "Period",
        [
            "1y",
            "6mo",
            "3mo",
            "1mo",
        ],
        index=0,
    )

with col3:
    interval = st.selectbox(
        "Timeframe",
        [
            "1d",
            "1h",
            "30m",
            "15m",
            "5m",
        ],
        index=0,
    )

# ==========================================================
# Analyze
# ==========================================================

if st.button("Analyze", type="primary"):

    try:

        # ==================================================
        # Load Market Data
        # ==================================================

        df = load_ohlcv(
            ticker=ticker,
            period=period,
            interval=interval,
        )

        # ==================================================
        # Technical Indicators
        # ==================================================

        df = add_indicators(df)

        levels = find_support_resistance(df)

        divergence = detect_rsi_divergence(df)

        market = classify_market_structure(df)

        trendlines = detect_trendlines(df)

        patterns = detect_patterns(df)

        # ==================================================
        # Indicator Intelligence Engine
        # ==================================================

        signal_results = run_signal_engine(
            df=df,
            market=market,
        )

        # ==================================================
        # AI Decision Engine
        # ==================================================

        decision = generate_decision(
            df=df,
            levels=levels,
            market=market,
            patterns=patterns,
            ticker=ticker,
        )

        consensus = calculate_consensus(
            decision
        )

        alignment = calculate_alignment(
            {
                "Current": decision
            }
        )

        confidence = calculate_confidence(
            decision,
            consensus,
            alignment,
        )

        summary_lines = build_summary(
            decision,
            consensus,
            alignment,
            confidence,
        )

        explanation_lines = generate_explanation(
            decision
        )

        setup = generate_trade_plan(
            df,
            levels,
            decision,
        )

        # ==================================================
        # Render Dashboard
        # ==================================================

        render_command_center(
            decision,
            consensus,
            alignment,
            confidence,
            market,
        )

        render_indicator_engine(
            signal_results
        )

        render_multi_timeframe(
            consensus,
            alignment,
        )

        render_summary(
            summary_lines
        )

        render_trade_plan(
            setup
        )

        render_chart(
            df,
            trendlines,
            levels,
            market,
            ticker,
        )

        render_patterns(
            patterns
        )

        render_market_structure(
            market
        )

        render_ai_analysis(
            explanation_lines,
            decision,
        )

    except Exception as e:

        st.exception(e)