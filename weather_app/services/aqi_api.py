import requests
from decouple import config


API_KEY = config('OPENWEATHER_API_KEY')


def fetch_aqi(lat, lon):
    url = (
        f'http://api.openweathermap.org/data/2.5/air_pollution'
        f'?lat={lat}'
        f'&lon={lon}'
        f'&appid={API_KEY}'
    )

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        pollution = data['list'][0]

        return {
            'aqi': pollution['main']['aqi'],
            'pm25': pollution['components']['pm2_5'],
            'pm10': pollution['components']['pm10'],
        }

    except requests.exceptions.RequestException as error:
        print(f'AQI API Error: {error}')
        return None