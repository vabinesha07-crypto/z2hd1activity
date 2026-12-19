import requests

def geocode_place(place):
    """Return coordinates for a place using Open-Meteo geocoding."""
    try:
        response = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": place, "count": 1, "language": "en", "format": "json"},
            timeout=8
        )
        response.raise_for_status()
        results = response.json().get("results") or []
        if not results:
            return None
        item = results[0]
        return {
            "name": item.get("name", place),
            "country": item.get("country", ""),
            "latitude": item["latitude"],
            "longitude": item["longitude"]
        }
    except (requests.RequestException, KeyError, ValueError, TypeError):
        return None
