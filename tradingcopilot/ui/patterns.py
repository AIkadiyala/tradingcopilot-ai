import streamlit as st

def render_patterns(patterns):
    st.subheader("Patterns")
    if patterns:
        cols = st.columns(min(len(patterns), 3))
        for idx, p in enumerate(patterns):
            with cols[idx % len(cols)]:
                pattern_text = "(UP)" if p.get("bias") == "Bullish" else "(DN)" if p.get("bias") == "Bearish" else "(--)"
                with st.container():
                    st.markdown(f"### {pattern_text} {p.get('pattern')}")
                    st.write(f"**Bias:** {p.get('bias')}")
                    st.write(f"**Confidence:** {p.get('confidence')}%")
    else:
        st.info("No significant patterns detected.")
