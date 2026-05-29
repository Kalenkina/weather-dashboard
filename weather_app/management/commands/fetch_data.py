import logging

from django.core.management.base import BaseCommand

from weather_app.models import WeatherData, AQIData

from weather_app.services.weather_api import fetch_weather
from weather_app.services.aqi_api import fetch_aqi


logger = logging.getLogger(__name__)


CITIES = [
    'Almaty',
    'Shymkent',
]


class Command(BaseCommand):
    help = 'Fetch weather and AQI data for cities'

    def handle(self, *args, **kwargs):

        self.stdout.write("Starting weather data fetch...")

        for city in CITIES:

            try:
                self.stdout.write(f"Fetching: {city}")

                weather = fetch_weather(city)

                if not weather:
                    logger.error(
                        f'Weather fetch failed for {city}'
                    )

                    self.stdout.write(
                        self.style.ERROR(
                            f'Weather fetch failed: {city}'
                        )
                    )

                    continue

                WeatherData.objects.create(
                    city=weather['city'],

                    temperature=weather['temperature'],
                    humidity=weather['humidity'],
                    pressure=weather['pressure'],

                    wind_speed=weather['wind_speed'],
                    cloudiness=weather['cloudiness'],

                    weather_description=weather['description']
                )

                aqi = fetch_aqi(
                    weather['lat'],
                    weather['lon']
                )

                if not aqi:
                    logger.error(
                        f'AQI fetch failed for {city}'
                    )

                    self.stdout.write(
                        self.style.ERROR(
                            f'AQI fetch failed: {city}'
                        )
                    )

                    continue

                AQIData.objects.create(
                    city=weather['city'],
                    aqi=aqi['aqi'],
                    pm25=aqi['pm25'],
                    pm10=aqi['pm10']
                )

                logger.info(
                    f'Data saved successfully for {city}'
                )

                self.stdout.write(
                    self.style.SUCCESS(
                        f'Successfully saved: {city}'
                    )
                )

            except Exception as e:

                logger.exception(
                    f'Unexpected error for {city}: {e}'
                )

                self.stdout.write(
                    self.style.ERROR(
                        f'Error for {city}: {e}'
                    )
                )

        self.stdout.write(
            self.style.SUCCESS(
                'All cities processed successfully'
            )
        )