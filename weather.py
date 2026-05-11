import requests

API_KEY = "your_api_key"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    r = requests.get(BASE_URL, params={"q": city, "appid": API_KEY, "units": "metric"})
    return r.json()
