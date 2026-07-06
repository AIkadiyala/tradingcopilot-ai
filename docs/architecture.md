# Architecture

TradingCopilot AI v2 is designed to separate chart analysis from the AI decision brain.

## Core pipeline

1. Load Data
2. Indicators
3. Pattern Detection
4. Market Structure
5. Decision Engine
6. Consensus Engine
7. Alignment Engine
8. Confidence Engine
9. AI Summary
10. Trade Plan
11. Dashboard

## Module responsibilities

- `analysis/`
  - Loads price data
  - Computes indicators
  - Detects patterns
  - Builds market structure
  - Supports multi-timeframe views

- `ai/`
  - Aggregates scores
  - Produces verdicts and grades
  - Calculates consensus and alignment
  - Produces confidence metrics
  - Builds user-facing summary text
  - Generates trade plans

## Design principles

- Confidence depends on both consensus and alignment
- AI logic should remain separate from raw chart analysis
- New timeframes can be added without changing the dashboard flow
- Each module has one responsibility
