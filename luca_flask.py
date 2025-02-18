from flask import Flask, render_template, request
import requests
app = Flask(__name__)

API_KEY = "86c505f7912ff738dcdc77333d75e997"
URL_KEY = "https://api.openweathermap.org/data/2.5/weather"

@app.route("/", methods=["GET", "POST"])
def home():
    params = {
        "q": "Toronto", 
        "appid": API_KEY,  
        "units": "metric",  
    }

    req = requests.get(URL_KEY, params=params)
    print(req.json())
    res = req.json()
   
  

    location = res.get("name")
    icon_get = res["weather"][0]["icon"]
    main = res["weather"][0]["main"]
    description = res["weather"][0]["description"]
    
    temp = res["main"]["temp"]
    feels_like = res["main"]["feels_like"]
    icon = f"https://openweathermap.org/img/wn/{icon_get}.png"


    return render_template("index.html", icon=icon, location=location, main=main, description=description, temp=temp, feels_like=feels_like)



@app.route("/<id>", methods=["GET", "POST"])
def weather(id):
    params = {
        "q": id, 
        "appid": API_KEY,  
        "units": "metric",  
    }

    req = requests.get(URL_KEY, params=params)
    print(req.json())
    res = req.json()
   
  

    location = res.get("name")
    icon_get = res["weather"][0]["icon"]
    main = res["weather"][0]["main"]
    description = res["weather"][0]["description"]
    
    temp = res["main"]["temp"]
    feels_like = res["main"]["feels_like"]
    icon = f"https://openweathermap.org/img/wn/{icon_get}.png"


    return render_template("index.html", icon=icon, location=location, main=main, description=description, temp=temp, feels_like=feels_like)

app.run(debug = True)