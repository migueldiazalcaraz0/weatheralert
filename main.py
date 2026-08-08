import requests
import os 
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")
CITY = "New York"
params = {
    "q": CITY,
    "appid": api_key,
    "units": "metric",
}

response = requests.get("https://api.openweathermap.org/data/2.5/weather",params=params)



data = response.json()

# print(response.status_code)
# print(response.json())


weather = data["weather"][0]["main"]

print(weather)



def check_rain():
    if weather == "Clouds":
        print("text")
    else:
        print("Nope")



check_rain()