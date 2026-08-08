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





print(response.status_code)
print(response.json())


