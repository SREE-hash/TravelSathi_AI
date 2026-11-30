
import requests
from datetime import date, datetime, timedelta


# Open-Meteo API URLs
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


# Convert weather codes into readable descriptions
def get_weather_description(code):

    weather_codes = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Dense Drizzle",
        61: "Slight Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Slight Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        80: "Rain Showers",
        81: "Moderate Rain Showers",
        82: "Violent Rain Showers",
        95: "Thunderstorm",
        96: "Thunderstorm with Hail",
        99: "Severe Thunderstorm with Hail"
    }

    return weather_codes.get(
        code,
        "Weather information unavailable"
    )


# Find destination coordinates
def get_coordinates(destination):

    try:

        params = {
            "name": destination,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        response = requests.get(
            GEOCODING_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        if not data.get("results"):
            return None

        location = data["results"][0]

        return {
            "name": location.get("name"),
            "country": location.get("country"),
            "latitude": location.get("latitude"),
            "longitude": location.get("longitude")
        }

    except requests.RequestException as error:

        return {
            "error": f"Location service error: {error}"
        }

    except ValueError:

        return {
            "error": "Invalid location response received."
        }


# Get destination weather
def get_weather(destination, start_date=None, end_date=None):

    try:

        # Get destination coordinates
        location = get_coordinates(destination)

        if not location:
            return {
                "error": "Destination could not be found."
            }

        if "error" in location:
            return location

        latitude = location["latitude"]
        longitude = location["longitude"]

        # Fetch weather forecast
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "precipitation",
                "weather_code",
                "wind_speed_10m"
            ],
            "daily": [
                "weather_code",
                "temperature_2m_max",
                "temperature_2m_min",
                "precipitation_probability_max"
            ],
            "timezone": "auto",
            "forecast_days": 16
        }

        response = requests.get(
            WEATHER_URL,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        current = data.get("current", {})
        daily = data.get("daily", {})

        # Current weather details
        current_weather = {
            "temperature_celsius": current.get("temperature_2m"),
            "feels_like_celsius": current.get("apparent_temperature"),
            "humidity_percent": current.get("relative_humidity_2m"),
            "precipitation_mm": current.get("precipitation"),
            "wind_speed_kmh": current.get("wind_speed_10m"),
            "condition": get_weather_description(
                current.get("weather_code")
            )
        }

        # Forecast details
        forecast = []

        dates = daily.get("time", [])

        for index, forecast_date in enumerate(dates):

            forecast.append({
                "date": forecast_date,
                "condition": get_weather_description(
                    daily["weather_code"][index]
                ),
                "maximum_temperature_celsius":
                    daily["temperature_2m_max"][index],
                "minimum_temperature_celsius":
                    daily["temperature_2m_min"][index],
                "rain_probability_percent":
                    daily["precipitation_probability_max"][index]
            })

        # Filter forecast by requested travel dates
        if start_date and end_date:

            filtered_forecast = []

            for day in forecast:

                if start_date <= day["date"] <= end_date:
                    filtered_forecast.append(day)

            forecast = filtered_forecast

        # Return structured weather information
        return {
            "destination": location["name"],
            "country": location["country"],
            "coordinates": {
                "latitude": latitude,
                "longitude": longitude
            },
            "current_weather": current_weather,
            "travel_forecast": forecast,
            "forecast_note": (
                "Forecasts are limited to the available "
                "16-day forecast period. Dates outside "
                "that period may not have forecast data."
            )
        }

    except requests.RequestException as error:

        return {
            "error": f"Weather API request failed: {error}"
        }

    except (ValueError, KeyError, TypeError, IndexError) as error:

        return {
            "error": f"Unable to process weather information: {error}"
        }


# Test the weather module independently
if __name__ == "__main__":

    destination = "Darjeeling"

    print("Fetching weather for:", destination)

    weather = get_weather(destination)

    if "error" in weather:
        print("Error:", weather["error"])
    else:
        print(weather)
