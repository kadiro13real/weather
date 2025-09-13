import requests
from flask import Flask,render_template 


app = Flask(__name__)
@app.route('/')
def home():
    url = "https://api.open-meteo.com/v1/forecast?latitude=34.6841&longitude=33.0379&current=temperature_2m,relative_humidity_2m,wind_speed_10m&timezone=Asia/Nicosia"
    response = requests.get(url)
    if response.status_code == 200:
        print(f"Success : {response.status_code}")

        response_json = response.json()
        temperature = response_json["current"]["temperature_2m"]
        humidity = response_json["current"]["relative_humidity_2m"]
        wind_speed = response_json["current"]["wind_speed_10m"]
            

        print(temperature)
        return render_template("index.html",temperature = temperature,humidity = humidity,wind_speed = wind_speed)
    else:
        print(f"Failed: {response.status_code}")
    print("hello")
        