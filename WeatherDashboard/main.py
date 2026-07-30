"""
main.py

Entry point of the Weather Dashboard application.
"""

from tkinter import Tk

import config
from gui import WeatherGUI


def main():
    """
    Creates the main application window
    and starts the Weather Dashboard.
    """

    root = Tk()

    app = WeatherGUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()