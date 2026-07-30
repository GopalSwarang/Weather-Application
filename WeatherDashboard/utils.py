"""
utils.py
Contains helper functions used throughout the Weather Dashboard.
"""

import json
import os
from datetime import datetime

import config


def format_timestamp(timestamp):
    """
    Convert UNIX timestamp to local date and time.
    """

    try:
        return datetime.fromtimestamp(timestamp).strftime("%d-%m-%Y %I:%M:%S %p")
    except Exception:
        return "N/A"


def format_time(timestamp):
    """
    Convert UNIX timestamp to 12-hour time format.
    """

    try:
        return datetime.fromtimestamp(timestamp).strftime("%I:%M:%S %p")
    except Exception:
        return "N/A"


def format_temperature(temp):
    """
    Add degree Celsius symbol.
    """

    try:
        return str(temp) + " °C"
    except Exception:
        return "N/A"


def format_humidity(humidity):
    """
    Add percentage symbol.
    """

    try:
        return str(humidity) + " %"
    except Exception:
        return "N/A"


def format_pressure(pressure):
    """
    Add pressure unit.
    """

    try:
        return str(pressure) + " hPa"
    except Exception:
        return "N/A"


def format_wind(speed):
    """
    Add wind speed unit.
    """

    try:
        return str(speed) + " m/s"
    except Exception:
        return "N/A"


def format_visibility(visibility):
    """
    Add visibility unit.
    """

    try:
        return str(visibility) + " km"
    except Exception:
        return "N/A"


def save_history(city):
    """
    Save searched city into history.json
    """

    history = load_history()

    if city not in history:
        history.append(city)

    try:
        with open(config.HISTORY_FILE, "w") as file:
            json.dump(history, file, indent=4)
    except Exception:
        pass


def load_history():
    """
    Load search history from history.json
    """

    if not os.path.exists(config.HISTORY_FILE):
        return []

    try:
        with open(config.HISTORY_FILE, "r") as file:
            return json.load(file)
    except Exception:
        return []


def clear_history():
    """
    Delete all saved search history.
    """

    try:
        with open(config.HISTORY_FILE, "w") as file:
            json.dump([], file)
    except Exception:
        pass