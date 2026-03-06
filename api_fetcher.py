import requests
from src.config import API_KEY, CITY, WEATHER_URL, AIR_QUALITY_URL


def get_weather():

    params = {
        "q": CITY,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(WEATHER_URL, params=params)

    return response.json()


def get_air_quality(lat, lon):

    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY
    }

    response = requests.get(AIR_QUALITY_URL, params=params)

    return response.json()