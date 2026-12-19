import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

def get_weather(destination):
    """Fetch a current/near-term forecast when Open-Meteo has coordinates."""
    try:
        geo = requests.get(
            GEOCODING_URL,
            params={"name": destination, "count": 1, "language": "en", "format": "json"},
            timeout=8
        )
        geo.raise_for_status()
        results = geo.json().get("results") or []
        if not results:
            return {"available": False, "message": "Weather location could not be found."}

        place = results[0]
        forecast = requests.get(
            FORECAST_URL,
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m",
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
                "forecast_days": 3,
                "timezone": "auto"
            },
            timeout=8
        )
        forecast.raise_for_status()
        data = forecast.json()
        current = data.get("current", {})
        daily = data.get("daily", {})
        return {
            "available": True,
            "location": f"{place.get('name', destination)}, {place.get('country', '')}",
            "temperature_c": current.get("temperature_2m"),
            "feels_like_c": current.get("apparent_temperature"),
            "humidity_percent": current.get("relative_humidity_2m"),
            "wind_kmh": current.get("wind_speed_10m"),
            "forecast_dates": daily.get("time", []),
            "max_c": daily.get("temperature_2m_max", []),
            "min_c": daily.get("temperature_2m_min", []),
            "rain_probability": daily.get("precipitation_probability_max", [])
        }
    except requests.RequestException:
        return {"available": False, "message": "Weather service is temporarily unavailable."}
    except (KeyError, ValueError, TypeError):
        return {"available": False, "message": "Weather information could not be processed."}
