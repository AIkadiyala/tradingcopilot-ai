# TradingCopilot AI v1

Phase 1 starter project for ticker analysis + ChatGPT explanation.

## What v1 does

- Pulls OHLCV price data
- Calculates EMA8, EMA21, EMA50, RSI, MACD
- Finds support and resistance
- Detects basic bullish RSI divergence
- Generates entry, stop, target, risk/reward, and confidence score
- Uses ChatGPT/OpenAI API for plain-English explanation when `OPENAI_API_KEY` is configured
- Includes an optional MCP server tool named `analyze_ticker`

## Install

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate  # Windows
pip install -r requirements.txt
cp .env.example .env
```

Add your OpenAI API key to `.env`.

## Run dashboard

```bash
streamlit run app.py
```

Then enter a ticker like `NVDA`, `TSLA`, `SPY`, or `AAPL`.

## Run MCP server

```bash
python -m tradingcopilot.mcp_server.server
```

Connect your MCP-compatible desktop client to this local server.

## TradingView integration note

This first version does not control TradingView Desktop directly yet. It gives you the analysis engine and ChatGPT setup generator first. The next step is adding TradingView Desktop/browser automation using Playwright or PyAutoGUI, or using TradingView alerts/webhooks to send live signals into this project.

## Educational disclaimer

This project is for learning and research only. It is not financial advice and does not guarantee profitable trades.
