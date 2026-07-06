import streamlit as st
from tradingcopilot.ui import status


def render_command_center(
    decision,
    consensus,
    alignment,
    confidence,
    market,
):
    """
    Render the AI Command Center.
    """

    st.divider()
    st.header("AI Command Center")

    # ==========================================================
    # Top Row
    # ==========================================================

    verdict = decision.get("verdict", "Hold")
    verdict_icon = status.verdict_icon(verdict)

    score = decision.get("score", 0)
    grade = decision.get("grade", "-")
    confidence_value = confidence.get("confidence", 0)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Verdict",
            f"{verdict_icon} {verdict}"
        )

    with col2:
        st.metric(
            "AI Score",
            f"{score}/100"
        )

    with col3:
        st.metric(
            "Grade",
            grade
        )

    with col4:
        st.metric(
            "Confidence",
            f"{confidence_value}%"
        )

    st.progress(score / 100)
    st.caption(f"AI Strength: {score}/100")

    # ==========================================================
    # Bottom Row
    # ==========================================================

    trend = market.get("trend", "Neutral")
    trend_icon = status.trend_icon(trend)

    consensus_text = status.consensus_text(consensus)

    alignment_score = alignment.get("alignment_score", 0)

    risk = status.risk_from_confidence(confidence_value)
    risk_icon = status.risk_emoji(risk)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Trend",
            f"{trend_icon} {trend}"
        )

    with col2:
        st.metric(
            "Consensus",
            consensus_text
        )

    with col3:
        st.metric(
            "Alignment",
            f"{alignment_score}%"
        )

    with col4:
        st.metric(
            "Risk",
            f"{risk_icon} {risk}"
        )

    st.progress(confidence_value / 100)
    st.caption(f"Confidence Strength: {confidence_value}%")