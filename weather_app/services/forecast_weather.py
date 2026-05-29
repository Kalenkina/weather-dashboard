import requests
from decouple import config

from collections import defaultdict
from datetime import datetime


API_KEY = config('OPENWEATHER_API_KEY')


def fetch_forecast(city='Almaty'):
    url = (
        f'https://api.openweathermap.org/data/2.5/forecast'
        f'?q={city}'
        f'&appid={API_KEY}'
        f'&units=metric'
    )

    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    result = []

    for item in data['list'][:8]:
        result.append({
            "time": item["dt_txt"].split(" ")[1][:5],
            "temp": item["main"]["temp"],
            "icon": get_icon(item["weather"][0]["main"]),
        })

    return result


def get_icon(weather):
    mapping={
        "Clouds": "☁️",
        "Rain": "🌧️",
        "Clear": "☀️",
        "Snow": "❄️",
        "Thunderstorm": "⛈️",
        "Drizzle": "🌦️",
    }

    return mapping.get(weather, "☁️")


def fetch_weekly_forecast(city='Almaty'):
    url = (
        f'https://api.openweathermap.org/data/2.5/forecast'
        f'?q={city}'
        f'&appid={API_KEY}'
        f'&units=metric'
    )

    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    grouped = defaultdict(list)

    for item in data['list']:
        date = item['dt_txt'].split(" ")[0]

        grouped[date].append({
            "temp": item["main"]["temp"],
            "weather": item["weather"][0]["main"],
        })

    result = []

    for date, values in grouped.items():

        avg_temp = sum(v["temp"] for v in values) / len(values)

        main_weather = max(
            set(v["weather"] for v in values),
            key=lambda w: sum(1 for v in values if v["weather"] == w)
        )

        result.append({
            "day": datetime.strptime(date, "%Y-%m-%d").strftime("%a"),
            "temp": round(avg_temp, 1),
            "icon": get_icon(main_weather),
        })

    return result[:5]

def fetch_meteogram(city='Almaty'):
    url = (
        f'https://api.openweathermap.org/data/2.5/forecast'
        f'?q={city}'
        f'&appid={API_KEY}'
        f'&units=metric'
    )

    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    labels = []
    temperature = []
    humidity = []
    rain = []
    wind_gust = []

    for item in data['list'][:8]:

        labels.append(item["dt_txt"].split(" ")[1][:5])

        temperature.append(item["main"]["temp"])
        humidity.append(item["main"]["humidity"])

        rain.append(
            item.get("rain", {}).get("3h", 0)
        )

        wind_gust.append(
            item.get("wind", {}).get("gust", item["wind"]["speed"])
        )

    return {
        "labels": labels,
        "temperature": temperature,
        "humidity": humidity,
        "rain": rain,
        "wind_gust": wind_gust
    }