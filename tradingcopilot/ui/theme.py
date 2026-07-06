"""
TradingCopilot AI v2
Global Theme
"""

# ============================
# COLORS
# ============================

PRIMARY = "#2563EB"      # Blue
SUCCESS = "#16A34A"      # Green
WARNING = "#F59E0B"      # Orange
DANGER = "#DC2626"       # Red
INFO = "#0891B2"         # Cyan

LIGHT_BG = "#F8FAFC"
CARD_BG = "#FFFFFF"
BORDER = "#E5E7EB"

TEXT = "#111827"
TEXT_LIGHT = "#6B7280"

# ============================
# VERDICT COLORS
# ============================

VERDICT_COLORS = {
    "Strong Buy": SUCCESS,
    "Buy": SUCCESS,
    "Hold": WARNING,
    "Wait": WARNING,
    "Avoid": DANGER,
    "Sell": DANGER,
}

# ============================
# GRADE COLORS
# ============================

GRADE_COLORS = {
    "A+": SUCCESS,
    "A": SUCCESS,
    "B": "#65A30D",
    "C": WARNING,
    "D": "#EA580C",
    "F": DANGER,
}

# ============================
# MARKET COLORS
# ============================

BULLISH = SUCCESS
BEARISH = DANGER
NEUTRAL = WARNING

# ============================
# SPACING
# ============================

CARD_PADDING = 18
SECTION_GAP = 30
CARD_RADIUS = 10

# ============================
# PROGRESS BAR
# ============================

PROGRESS_HEIGHT = 14

# ============================
# FONTS
# ============================

TITLE_SIZE = 32
HEADER_SIZE = 24
SUBHEADER_SIZE = 18
BODY_SIZE = 14
SMALL_SIZE = 12

# ============================
# STATUS ICONS
# ============================

STATUS_ICONS = {
    "Strong Buy": "🟢",
    "Buy": "🟢",
    "Hold": "🟡",
    "Wait": "🟡",
    "Avoid": "🔴",
    "Sell": "🔴",
}

TREND_ICONS = {
    "Bullish": "📈",
    "Bearish": "📉",
    "Neutral": "➖",
}

RISK_ICONS = {
    "Low": "🟢",
    "Medium": "🟡",
    "High": "🔴",
}


def verdict_color(verdict):
    return VERDICT_COLORS.get(verdict, INFO)


def grade_color(grade):
    return GRADE_COLORS.get(grade, INFO)


def trend_color(trend):
    if trend == "Bullish":
        return SUCCESS
    elif trend == "Bearish":
        return DANGER
    return WARNING


def status_icon(verdict):
    return STATUS_ICONS.get(verdict, "⚪")
