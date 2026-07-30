"""
gui.py

Creates the graphical user interface for the Weather Dashboard.
"""

from tkinter import *
from tkinter import ttk, messagebox

import config
import utils
from weather_api import WeatherAPI


class WeatherGUI:

    def __init__(self, root):

        self.root = root
        self.api = WeatherAPI()

        self.setup_window()

        self.create_header()

        self.create_search_section()

        self.create_weather_section()

    # -----------------------------------------------------

    def setup_window(self):

        self.root.title(config.APP_TITLE)

        self.root.geometry(
            str(config.WINDOW_WIDTH) + "x" +
            str(config.WINDOW_HEIGHT)
        )

        self.root.configure(bg=config.WINDOW_BACKGROUND)

        self.root.resizable(False, False)

    # -----------------------------------------------------

    def create_header(self):

        self.title_label = Label(
            self.root,
            text="🌤 Weather Dashboard",
            font=(config.FONT_FAMILY, 24, "bold"),
            bg=config.WINDOW_BACKGROUND,
            fg="#003366"
        )

        self.title_label.pack(pady=20)

    # -----------------------------------------------------

    def create_search_section(self):

        frame = Frame(
            self.root,
            bg=config.WINDOW_BACKGROUND
        )

        frame.pack(pady=10)

        Label(
            frame,
            text="City",
            font=(config.FONT_FAMILY, 12, "bold"),
            bg=config.WINDOW_BACKGROUND
        ).grid(row=0, column=0, padx=10)

        self.city_var = StringVar()

        self.city_entry = ttk.Entry(
            frame,
            textvariable=self.city_var,
            width=35,
            font=(config.FONT_FAMILY, 12)
        )

        self.city_entry.grid(row=0, column=1)

        self.city_entry.insert(0, config.DEFAULT_CITY)

        self.search_button = Button(
            frame,
            text="Search",
            command=self.search_weather,
            bg="#4CAF50",
            fg="white",
            font=(config.FONT_FAMILY, 11, "bold"),
            width=10
        )

        self.search_button.grid(row=0, column=2, padx=10)

    # -----------------------------------------------------

    def create_weather_section(self):

        self.weather_frame = Frame(
            self.root,
            bg="white",
            bd=2,
            relief=RIDGE
        )

        self.weather_frame.pack(
            padx=20,
            pady=20,
            fill=BOTH,
            expand=True
        )

        self.labels = {}

        fields = [

            "City",

            "Country",

            "Weather",

            "Description",

            "Temperature",

            "Feels Like",

            "Humidity",

            "Pressure",

            "Wind Speed",

            "Visibility"

        ]

        row = 0

        for field in fields:

            Label(

                self.weather_frame,

                text=field,

                font=(config.FONT_FAMILY, 12, "bold"),

                bg="white",

                anchor="w"

            ).grid(

                row=row,

                column=0,

                sticky="w",

                padx=15,

                pady=10

            )

            value = Label(

                self.weather_frame,

                text="--",

                font=(config.FONT_FAMILY, 12),

                bg="white",

                fg="blue",

                anchor="w"

            )

            value.grid(

                row=row,

                column=1,

                sticky="w",

                padx=20

            )

            self.labels[field] = value

            row += 1

    # -----------------------------------------------------

    def search_weather(self):

        city = self.city_var.get()

        success, result = self.api.get_weather(city)

        if not success:

            messagebox.showerror(

                "Error",

                result

            )

            return

        utils.save_history(city)

        self.labels["City"].config(

            text=result["city"]

        )

        self.labels["Country"].config(

            text=result["country"]

        )

        self.labels["Weather"].config(

            text=result["weather"]

        )

        self.labels["Description"].config(

            text=result["description"]

        )

        self.labels["Temperature"].config(

            text=utils.format_temperature(

                result["temperature"]

            )

        )

        self.labels["Feels Like"].config(

            text=utils.format_temperature(

                result["feels_like"]

            )

        )

        self.labels["Humidity"].config(

            text=utils.format_humidity(

                result["humidity"]

            )

        )

        self.labels["Pressure"].config(

            text=utils.format_pressure(

                result["pressure"]

            )

        )

        self.labels["Wind Speed"].config(

            text=utils.format_wind(

                result["wind_speed"]

            )

        )

        self.labels["Visibility"].config(

            text=utils.format_visibility(

                result["visibility"]

            )

        )