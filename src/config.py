import flet as ft

# Background
BG = "#09090F"
SURFACE = "#12121E"
CARD = "#1A1A2A"

# Primary
PURPLE = "#A855F7"
PINK = "#EC4899"
CYAN = "#06B6D4"
ROSE = "#F43F5E"

# Status
SUCCESS = "#34D399"
DANGER = "#FB7185"
WARNING = "#FBBF24"

# Text
TEXT_PRIMARY = "#F8FAFC"
TEXT_DARK = "#171725"
TEXT_SECONDARY = "#A1A1B5"
TEXT_MUTED = "#454559"

# UI
BORDER = "#303044"
CARD_RADIUS = 18
BUTTON_RADIUS = 14


DIFFICULTIES = {
    "Easy" : {
        "range": (0, 10),
        "attempts": 3,
        "base_score": 100,
        "color": "#0891B2",
        "selected_color": "#22D3EE",
        "description": "A relaxed challenge",
        "icon" : ft.Icons.ECO,
        "icon_color" : "#99F6E4",
    },
    "Medium" : {
        "range": (0, 100),
        "attempts": 6,
        "base_score": 300,
        "color": "#9333EA",
        "selected_color": "#C084FC",
        "description": "A balanced challenge",
        "icon" : ft.Icons.BOLT,
        "icon_color" : "#E9D5FF",
    },
    "Hard" : {
        "range": (0, 500),
        "attempts": 8,
        "base_score": 500,
        "color": "#FB7185",
        "selected_color": "#FDA4AF",
        "description": "Only for brave players",
        "icon" : ft.Icons.LOCAL_FIRE_DEPARTMENT,
        "icon_color" : "#FFE4E6",
    },
}

WIN, LOSE, QUIT, PLAYING = "won", "lost", "quit", "playing"
LOW, HIGH = "low", "high"
LOSE_SCORE = -40
QUIT_SCORE = -50

EASY = "Easy"
MEDIUM = "Medium"
HARD = "Hard"

LOW_HINTS_TEXT = {
    "main": "Too Low!",
    "secondary": "Try a bigger number",
} 
HIGH_HINTS_TEXT = {
    "main": "Too High!",
    "secondary": "Try a smaller number",
}
WIN_MSG = "افرین درست حدس زدی"