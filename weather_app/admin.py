from django.contrib import admin
from .models import WeatherData, AQIData

admin.site.register(WeatherData)
admin.site.register(AQIData)