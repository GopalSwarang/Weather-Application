"""
config.py
Stores all configuration values used by the Weather Dashboard.
"""

# ==============================
# OpenWeatherMap API Settings
# ==============================

API_KEY = "YOUR_OPENWEATHER_API_KEY"

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

UNITS = "metric"

# ==============================
# Application Settings
# ==============================

APP_TITLE = "Weather Dashboard"

WINDOW_WIDTH = 850
WINDOW_HEIGHT = 700

WINDOW_BACKGROUND = "#EAF4FC"

FONT_FAMILY = "Segoe UI"

DEFAULT_CITY = "Mumbai"

HISTORY_FILE = "history.json"

REFRESH_TIME = 600000      # 10 Minutes