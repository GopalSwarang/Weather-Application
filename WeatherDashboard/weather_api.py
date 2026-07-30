"""
weather_api.py
Handles all communication with the OpenWeatherMap API.
"""

import json
import urllib.request
import urllib.error

import config


class WeatherAPI:
    """Fetches weather information from OpenWeatherMap."""

    def __init__(self):
        self.api_key = config.API_KEY
        self.base_url = config.BASE_URL
        self.units = config.UNITS

    def get_weather(self, city):
        """
        Fetch weather data for the given city.

        Returns:
            tuple (success, data)

            success = True  -> data contains weather information
            success = False -> data contains error message
        """

        city = city.strip()

        if city == "":
            return False, "City name cannot be empty."

        url = (
            self.base_url
            + "?q="
            + city
            + "&appid="
            + self.api_key
            + "&units="
            + self.units
        )

        try:
            response = urllib.request.urlopen(url, timeout=10)
            data = json.loads(response.read().decode("utf-8"))

            if str(data.get("cod")) != "200":
                return False, data.get("message", "Unable to fetch weather.")

            weather_data = {
                "city": data.get("name", ""),
                "country": data["sys"].get("country", ""),
                "weather": data["weather"][0].get("main", ""),
                "description": data["weather"][0].get("description", "").title(),
                "temperature": data["main"].get("temp", ""),
                "feels_like": data["main"].get("feels_like", ""),
                "humidity": data["main"].get("humidity", ""),
                "pressure": data["main"].get("pressure", ""),
                "wind_speed": data["wind"].get("speed", ""),
                "visibility": data.get("visibility", 0) / 1000,
                "clouds": data["clouds"].get("all", ""),
                "sunrise": data["sys"].get("sunrise", ""),
                "sunset": data["sys"].get("sunset", ""),
                "updated_at": data.get("dt", "")
            }

            return True, weather_data

        except urllib.error.HTTPError:
            return False, "City not found."

        except urllib.error.URLError:
            return False, "Please check your Internet connection."

        except Exception:
            return False, "Unexpected error occurred."