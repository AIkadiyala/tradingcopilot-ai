import streamlit as st

def render_ai_analysis(explanation_lines, decision):
    st.subheader("AI Analysis")
    st.markdown(f"**Overall Score: {decision.get('score')}/100**")
    for symbol, line in explanation_lines:
        st.write(f"{symbol} {line}")
