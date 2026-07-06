import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def render_chart(df, trendlines, levels, market, ticker):
    fig = make_subplots(
        rows=3,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=[0.58, 0.20, 0.22],
        subplot_titles=("Price", "Volume", "RSI")
    )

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

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df.get("EMA21"),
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
            y=df.get("RSI14"),
            name="RSI",
            line=dict(color="orange", width=2.5)
        ),
        row=3,
        col=1
    )

    # Trendlines
    if trendlines and len(trendlines.get("lows", [])) >= 2:
        x = [trendlines["lows"][-2][0], trendlines["lows"][-1][0]]
        y = [trendlines["lows"][-2][1], trendlines["lows"][-1][1]]
        fig.add_trace(go.Scatter(x=x, y=y, mode="lines", name="Support Trendline"), row=1, col=1)

    if trendlines and len(trendlines.get("highs", [])) >= 2:
        x = [trendlines["highs"][-2][0], trendlines["highs"][-1][0]]
        y = [trendlines["highs"][-2][1], trendlines["highs"][-1][1]]
        fig.add_trace(go.Scatter(x=x, y=y, mode="lines", name="Resistance Trendline"), row=1, col=1)

    # RSI guide lines
    fig.add_hline(y=70, row=3, col=1, line_dash="dash", line_color="red")
    fig.add_hline(y=30, row=3, col=1, line_dash="dash", line_color="green")
    fig.add_hline(y=50, row=3, col=1, line_dash="dot", line_color="gray")

    # Support/Resistance
    for idx, s in enumerate(levels.get("support", [])[:3], 1):
        fig.add_hline(y=s, row=1, col=1, line_dash="dot", line_color="green", annotation_text=f"S{idx} {s:.0f}")
    for idx, r in enumerate(levels.get("resistance", [])[:3], 1):
        fig.add_hline(y=r, row=1, col=1, line_dash="dot", line_color="red", annotation_text=f"R{idx} {r:.0f}")

    fig.update_layout(height=1100, xaxis_rangeslider_visible=False, hovermode="x unified")

    st.subheader("📈 Chart")
    st.plotly_chart(fig, use_container_width=True)
