import streamlit as st

def render_summary(summary_lines):
    st.subheader("🤖 AI Summary")
    for label, message in summary_lines:
        st.write(f"**{label}:** {message}")
