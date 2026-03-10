import requests
from django.shortcuts import render
from urllib.parse import quote
from datetime import datetime

def index(request):

    city = request.GET.get('city')
    context = {}

    if city:
        api_key = "7f47a595b35f38cd2946dbb16e49b9f3"
        city_encoded = quote(city)
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city_encoded}&appid={api_key}&units=metric"

        response = requests.get(url)
        data = response.json()

        if data.get("cod") == 200:

            icon = data["weather"][0]["icon"]
            icon_url = f"http://openweathermap.org/img/wn/{icon}@2x.png"

            context = {
    "city": city,
    "temp": data["main"]["temp"],
    "description": data["weather"][0]["description"],
    "icon": icon_url,
    "humidity": data["main"]["humidity"],
    "wind": data["wind"]["speed"],
    "pressure": data["main"]["pressure"],
    "feels_like": data["main"]["feels_like"],
    "date": datetime.now(),
    "country": data["sys"]["country"],
}

        else:
            context["error"] = "City not found or API error"

    return render(request, "weather.html", context)













