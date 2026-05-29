from django.db import models


class WeatherData(models.Model):
    class Meta:
        ordering = ['created_at']

    city = models.CharField(max_length=100)

    temperature = models.FloatField()
    humidity = models.IntegerField()
    pressure = models.IntegerField()

    wind_speed = models.FloatField(default=0)
    cloudiness = models.FloatField(default=0)

    weather_description = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city} - {self.temperature}°C"


class AQIData(models.Model):
    class Meta:
        ordering = ['created_at']
    city = models.CharField(max_length=100)

    aqi = models.IntegerField()

    pm25 = models.FloatField()
    pm10 = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city} - AQI {self.aqi}"