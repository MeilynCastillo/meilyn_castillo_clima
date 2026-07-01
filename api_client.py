import requests

API_URL = "https://api.open-meteo.com/v1/forecast"

def obtener_clima(lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True
    }
    response = requests.get(API_URL, params=params, timeout=10)

    if response.status_code == 200:
        return response.json()["current_weather"]
    else:
        return {}
