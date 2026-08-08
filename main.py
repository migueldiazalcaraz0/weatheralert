import os
import requests

API_KEY = os.environ.get("OPENWEATHER_API_KEY", "PASTE_YOUR_KEY_HERE")
CITY = "London"

url = "https://api.openweathermap.org/data/2.5/weather"
params = {
    "q": CITY,
    "appid": API_KEY,
    "units": "metric",
}

response = requests.get(url, params=params)

print(response.status_code)
print(response.json())
