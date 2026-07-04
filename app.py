import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from tradingcopilot.analysis.data import load_ohlcv
from tradingcopilot.analysis.indicators import add_indicators
from tradingcopilot.analysis.levels import find_support_resistance
from tradingcopilot.analysis.divergence import detect_rsi_divergence

from tradingcopilot.analysis.market_structure import classify_market_structure
from tradingcopilot.analysis.trendlines import detect_trendlines
from tradingcopilot.analysis.patterns import detect_patterns

# AI Decision Engine
from tradingcopilot.ai.decision_engine import calculate_decision, generate_explanation
from tradingcopilot.ai.trade_plan import generate_trade_plan


# --------------------------------------------------------
# Page Configuration
# --------------------------------------------------------

st.set_page_config(
    page_title="TradingCopilot AI v1",
    layout="wide"
)

st.title("TRADINGCOPILOT AI v1")
st.caption(
    "AI Trading Assistant | EMA21 | Support & Resistance | RSI Divergence | "
    "Market Structure | Trendlines"
)

# --------------------------------------------------------
# User Inputs
# --------------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    ticker = st.text_input("Ticker", "NVDA").upper()

with col2:
    period = st.selectbox(
        "Period",
        ["1y", "6mo", "3mo", "1mo"],
        index=0
    )

with col3:
    interval = st.selectbox(
        "Timeframe",
        ["1d", "1h", "30m", "15m", "5m"],
        index=0
    )

# --------------------------------------------------------
# Analyze Button
# --------------------------------------------------------

if st.button("Analyze", type="primary"):

    try:

        # ------------------------------------------------
        # Load Data
        # ------------------------------------------------

        df = load_ohlcv(
            ticker,
            period=period,
            interval=interval
        )

        # ------------------------------------------------
        # Indicators
        # ------------------------------------------------

        df = add_indicators(df)

        levels = find_support_resistance(df)

        divergence = detect_rsi_divergence(df)

        market = classify_market_structure(df)

        trendlines = detect_trendlines(df)
        patterns = detect_patterns(df)

        # ================================================
        # AI Decision Engine
        # ================================================
        
        decision = calculate_decision(df, ticker, levels, market, patterns)
        
        setup = generate_trade_plan(df, levels, decision)
        
        explanation_lines = generate_explanation(decision)

        # ------------------------------------------------
        # Chart
        # ------------------------------------------------

        fig = make_subplots(
            rows=3,
            cols=1,
            shared_xaxes=True,
            vertical_spacing=0.03,
            row_heights=[0.58, 0.20, 0.22],
            subplot_titles=("Price", "Volume", "RSI")
        )

        # Candlesticks
        fig.add_trace(
            go.Candlestick(
                x=df.index,
                open=df["Open"],
                high=df["High"],
                low=df["Low"],
                close=df["Close"],
                name=ticker
            ),
            row=1,
            col=1
        )

        # EMA21
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df["EMA21"],
                name="EMA21",
                line=dict(color="royalblue", width=3)
            ),
            row=1,
            col=1
        )

        colors = [
            "green" if c >= o else "red"
            for o, c in zip(df["Open"], df["Close"])
        ]

        fig.add_trace(
            go.Bar(
                x=df.index,
                y=df["Volume"],
                marker_color=colors,
                name="Volume"
            ),
            row=2,
            col=1
        )

        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df["RSI14"],
                name="RSI",
                line=dict(color="orange", width=2.5)
            ),
            row=3,
            col=1
        )

        # ------------------------------------------------
        # Trendlines
        # ------------------------------------------------

        if len(trendlines["lows"]) >= 2:

            x = [
                trendlines["lows"][-2][0],
                trendlines["lows"][-1][0]
            ]

            y = [
                trendlines["lows"][-2][1],
                trendlines["lows"][-1][1]
            ]

            fig.add_trace(
                go.Scatter(
                    x=x,
                    y=y,
                    mode="lines",
                    name="Support Trendline"
                ),
                row=1,
                col=1
            )

        if len(trendlines["highs"]) >= 2:

            x = [
                trendlines["highs"][-2][0],
                trendlines["highs"][-1][0]
            ]

            y = [
                trendlines["highs"][-2][1],
                trendlines["highs"][-1][1]
            ]

            fig.add_trace(
                go.Scatter(
                    x=x,
                    y=y,
                    mode="lines",
                    name="Resistance Trendline"
                ),
                row=1,
                col=1
            )

        # ------------------------------------------------
        # RSI Guide Lines
        # ------------------------------------------------

        fig.add_hline(
            y=70,
            row=3,
            col=1,
            line_dash="dash",
            line_color="red"
        )

        fig.add_hline(
            y=30,
            row=3,
            col=1,
            line_dash="dash",
            line_color="green"
        )

        fig.add_hline(
            y=50,
            row=3,
            col=1,
            line_dash="dot",
            line_color="gray"
        )

        # ------------------------------------------------
        # Market Structure Labels
        # ------------------------------------------------

        for swing in market["recent_structure"]:

            fig.add_annotation(

                x=swing["date"],
                y=swing["price"],

                text=swing["type"],

                showarrow=True,

                arrowhead=2,

                arrowsize=1,

                arrowwidth=2,

                ax=0,

                ay=-35 if swing["type"] in ["HL", "HH"] else 35,

                bgcolor=(
                    "green"
                    if swing["type"] in ["HH", "HL"]
                    else "red"
                ),

                font=dict(
                    color="white",
                    size=11
                )
            )

        # ------------------------------------------------
        # Support / Resistance
        # ------------------------------------------------

        for idx, s in enumerate(levels["support"][:3], 1):
            fig.add_hline(
                y=s,
                row=1,
                col=1,
                line_dash="dot",
                line_color="green",
                annotation_text=f"S{idx} {s:.0f}"
            )

        for idx, r in enumerate(levels["resistance"][:3], 1):
            fig.add_hline(
                y=r,
                row=1,
                col=1,
                line_dash="dot",
                line_color="red",
                annotation_text=f"R{idx} {r:.0f}"
            )

        fig.update_layout(
            height=1100,
            xaxis_rangeslider_visible=False,
            hovermode="x unified"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ------------------------------------------------
        # AI Decision Card (Hero Section)
        # ------------------------------------------------

        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"### {decision['verdict_text']} {decision['verdict']}")
            st.caption(decision['verdict'])
        
        with col2:
            st.metric("Score", f"{decision['score']}/100")
        
        with col3:
            st.metric("Grade", decision['grade'])
        
        with col4:
            st.metric("Confidence", decision['stars'])

        # ------------------------------------------------
        # Market Structure
        # ------------------------------------------------

        st.subheader("MARKET STRUCTURE")

        trend = market.get("trend", "Unknown")
        trend_text = "(UP)" if "up" in trend.lower() else "(DOWN)" if "down" in trend.lower() else "(--)"
        st.markdown(f"**Trend:** {trend_text} {trend}")

        st.write("**Recent Swings**")
        for swing in market["recent_structure"]:
            arrow = "(+)" if swing["type"] in ["HH", "HL"] else "(-)"
            color = "[UP]" if swing["type"] in ["HH", "HL"] else "[DN]"
            st.caption(
                f"{color} {swing['type']} {arrow} @ ${swing['price']:.2f} on {swing['date'].strftime('%Y-%m-%d')}"
            )

        # ------------------------------------------------
        # Detected Patterns
        # ------------------------------------------------

        st.subheader("DETECTED PATTERNS")

        if patterns:
            cols = st.columns(min(len(patterns), 3))
            for idx, p in enumerate(patterns):
                with cols[idx % len(cols)]:
                    pattern_text = "(UP)" if p["bias"] == "Bullish" else "(DN)" if p["bias"] == "Bearish" else "(--)"
                    bias_color = "[BULL]" if p["bias"] == "Bullish" else "[BEAR]" if p["bias"] == "Bearish" else "[NEUT]"
                    with st.container(border=True):
                        st.markdown(f"### {pattern_text} {p['pattern']}")
                        st.divider()
                        st.write(f"**Bias:** {bias_color} {p['bias']}")
                        st.write(f"**Confidence:** {p['confidence']}%")
        else:
            st.info("No significant patterns detected.")

        # ------------------------------------------------
        # Trade Setup / Trade Plan
        # ------------------------------------------------

        st.subheader("TRADE PLAN")

        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Entry", f"${setup['entry']}" if isinstance(setup['entry'], (int, float)) else setup['entry'])
        
        with col2:
            st.metric("Stop", f"${setup['stop']}" if isinstance(setup['stop'], (int, float)) else setup['stop'])
        
        with col3:
            st.metric("Risk", f"${setup['risk']}" if setup['risk'] and isinstance(setup['risk'], (int, float)) else setup['risk'] or "--")
        
        with col4:
            st.metric("R:R Ratio", setup['risk_reward'])

        st.divider()
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.write("**Target 1**")
            st.write(f"$ {setup['target_1']}")
        
        with col2:
            st.write("**Target 2 (Primary)**")
            st.write(f"$ {setup['target_2']}")
        
        with col3:
            st.write("**Target 3**")
            st.write(f"$ {setup['target_3']}")

        # ------------------------------------------------
        # AI Analysis Breakdown
        # ------------------------------------------------

        st.subheader("AI ANALYSIS")

        st.markdown(f"**Overall Score: {decision['score']}/100**")
        
        for symbol, line in explanation_lines:
            st.write(f"{symbol} {line}")

    except Exception as e:

        st.error(str(e))