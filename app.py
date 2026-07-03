import streamlit as st
import plotly.graph_objects as go
from tradingcopilot.analysis.data import load_ohlcv
from tradingcopilot.analysis.indicators import add_indicators
from tradingcopilot.analysis.levels import find_support_resistance
from tradingcopilot.analysis.divergence import detect_rsi_divergence
from tradingcopilot.analysis.trade_setup import build_trade_setup
from tradingcopilot.ai.explain import explain_setup

st.set_page_config(page_title="TradingCopilot AI v1", layout="wide")
st.title("TradingCopilot AI v1")
st.caption("Phase 1: ticker analysis, RSI/MACD/EMA, support/resistance, divergence, and trade setup draft.")

col1, col2, col3 = st.columns(3)
with col1:
    ticker = st.text_input("Ticker", "NVDA").upper().strip()
with col2:
    period = st.selectbox("Lookback", ["3mo", "6mo", "1y", "2y"], index=2)
with col3:
    interval = st.selectbox("Timeframe", ["1d", "1h", "30m", "15m", "5m"], index=0)

if st.button("Analyze", type="primary"):
    try:
        df = load_ohlcv(ticker, period=period, interval=interval)
        df = add_indicators(df)
        levels = find_support_resistance(df)
        div = detect_rsi_divergence(df)
        setup = build_trade_setup(ticker, df, levels, div)
        explanation = explain_setup(setup)

        fig = go.Figure()
        fig.add_trace(go.Candlestick(x=df.index, open=df["Open"], high=df["High"], low=df["Low"], close=df["Close"], name=ticker))
        fig.add_trace(go.Scatter(x=df.index, y=df["EMA21"], name="EMA21"))
        for s in levels["support"][:3]:
            fig.add_hline(y=s, line_dash="dot", annotation_text=f"Support {s:.2f}")
        for r in levels["resistance"][:3]:
            fig.add_hline(y=r, line_dash="dot", annotation_text=f"Resistance {r:.2f}")
        fig.update_layout(height=600, xaxis_rangeslider_visible=False)
        st.plotly_chart(fig, use_container_width=True)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Bias", setup["bias"])
        c2.metric("Entry", setup["entry"])
        c3.metric("Stop", setup["stop"])
        c4.metric("Risk/Reward", setup["risk_reward"])

        st.subheader("Trade Setup")
        st.json(setup)
        st.subheader("AI Explanation")
        st.write(explanation)
    except Exception as e:
        st.error(str(e))
