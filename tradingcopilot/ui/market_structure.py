import streamlit as st
from tradingcopilot.ui import status


def render_market_structure(market):
    st.subheader("Market Structure")
    trend = market.get("trend", "Unknown")
    icon = status.trend_icon(trend)
    st.markdown(f"**Trend:** {icon} {trend}")

    st.write("**Recent Swings**")
    for swing in market.get("recent_structure", []):
        arrow = "(+)" if swing.get("type") in ["HH", "HL"] else "(-)"
        color = "[UP]" if swing.get("type") in ["HH", "HL"] else "[DN]"
        st.caption(f"{color} {swing.get('type')} {arrow} @ ${swing.get('price'):.2f} on {swing.get('date').strftime('%Y-%m-%d')}")
