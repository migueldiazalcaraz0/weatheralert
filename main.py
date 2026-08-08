import requests
import os 
from dotenv import load_dotenv
import json
load_dotenv()
api_key = os.getenv("API_KEY")
CITY = "New York"
params = {
    "lat": "38.552",
    "lon": "-122.826",
    "appid": api_key,
    "units": "imperial",
    "cnt": 4,
}

response = requests.get("https://api.openweathermap.org/data/2.5/forecast",params=params)



data = response.json()

# print(response.status_code)
# print(data)
# print(json.dumps(data, indent=2))


# weather = data["weather"][0]["main"]

# print(weather)

def check_rain():
    for entry in data["list"]:
        time = entry["dt_txt"]
        condition = entry["weather"][0]["main"]
        if condition != "Rain":
            pass
        elif condition == "Rain":
            print("bring umbrella")
            
            
            
            
check_rain()
