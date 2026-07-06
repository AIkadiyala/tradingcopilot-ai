import streamlit as st
from tradingcopilot.ui import status


def render_multi_timeframe(consensus, alignment):
    st.subheader("🌍 Multi-Timeframe Engine")
    st.write(f"**{status.consensus_text(consensus)}**")
    st.write(f"**Alignment Score:** {alignment.get('alignment_score')}%")
    st.caption("Multi-timeframe aggregation across higher/lower timeframes")
