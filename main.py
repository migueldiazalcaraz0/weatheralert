import requests
import os 
from dotenv import load_dotenv
import json
from twilio.rest import Client


## Boring stuff 
load_dotenv()
api_key = os.getenv("API_KEY")
account_sid = os.environ["ACCOUNT_SID"]
auth_token = os.environ["AUTH_TOKEN"]

client = Client(account_sid, auth_token)


##location stuff
params = {
    "lat": "38.552",
    "lon": "-122.826",
    "appid": api_key,
    "units": "imperial",
    "cnt": 4,
}


### API stuff
response = requests.get("https://api.openweathermap.org/data/2.5/forecast",params=params)


data = response.json()

print(response.status_code)



            
    
def sendmessage():
    message = client.messages.create(
    body = "sms_appointment_reminders",
    from_="+17372324091",
    to = "+17072803424",
)

    print(message.sid)

def check_rain():
    for entry in data["list"]:
        time = entry["dt_txt"]
        condition = entry["weather"][0]["main"]
        if condition != "Rain":
            print("It will not Rain today!")
        elif condition == "Rain":
            print("bring umbrella")
            sendmessage()


check_rain()