"""
Unit tests for TradingCopilot UI theme helpers.
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from tradingcopilot.ui.theme import (
    verdict_color,
    grade_color,
    trend_color,
    status_icon,
    STATUS_ICONS,
    VERDICT_COLORS,
    GRADE_COLORS,
)


def test_verdict_color_known():
    assert verdict_color("Strong Buy") == VERDICT_COLORS["Strong Buy"]
    assert verdict_color("Sell") == VERDICT_COLORS["Sell"]


def test_verdict_color_default():
    assert verdict_color("Unknown") == "#0891B2"


def test_grade_color_known():
    assert grade_color("A+") == GRADE_COLORS["A+"]
    assert grade_color("F") == GRADE_COLORS["F"]


def test_grade_color_default():
    assert grade_color("Z") == "#0891B2"


def test_trend_color():
    assert trend_color("Bullish") == "#16A34A"
    assert trend_color("Bearish") == "#DC2626"
    assert trend_color("Neutral") == "#F59E0B"


def test_status_icon():
    assert status_icon("Buy") == STATUS_ICONS["Buy"]
    assert status_icon("Hold") == STATUS_ICONS["Hold"]
    assert status_icon("Unknown") == "⚪"
