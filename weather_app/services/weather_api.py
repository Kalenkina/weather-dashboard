import requests
from decouple import config


API_KEY = config('OPENWEATHER_API_KEY')


def fetch_weather(city='Almaty'):
    url = (
        f'https://api.openweathermap.org/data/2.5/weather'
        f'?q={city}'
        f'&appid={API_KEY}'
        f'&units=metric'
    )

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        return {
            'city': data['name'],

            'temperature': data['main']['temp'],
            'humidity': data['main']['humidity'],
            'pressure': data['main']['pressure'],

            'wind_speed': data['wind']['speed'],
            'cloudiness': data['clouds']['all'],

            'description': data['weather'][0]['description'],

            'lat': data['coord']['lat'],
            'lon': data['coord']['lon'],
        }

    except requests.exceptions.RequestException as error:
        print(f'Weather API Error: {error}')
        return None