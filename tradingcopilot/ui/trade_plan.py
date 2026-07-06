import streamlit as st

def render_trade_plan(setup):
    st.subheader("🎯 Trade Plan")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Entry", f"${setup.get('entry')}" if isinstance(setup.get('entry'), (int, float)) else setup.get('entry'))
    with col2:
        st.metric("Stop", f"${setup.get('stop')}" if isinstance(setup.get('stop'), (int, float)) else setup.get('stop'))
    with col3:
        st.metric("Risk", f"${setup.get('risk')}" if setup.get('risk') and isinstance(setup.get('risk'), (int, float)) else setup.get('risk') or "--")
    with col4:
        st.metric("R:R Ratio", setup.get('risk_reward'))

    st.divider()
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write("**Target 1**")
        st.write(f"$ {setup.get('target_1')}")
    with col2:
        st.write("**Target 2 (Primary)**")
        st.write(f"$ {setup.get('target_2')}")
    with col3:
        st.write("**Target 3**")
        st.write(f"$ {setup.get('target_3')}")
