from django.shortcuts import render
from django.http import JsonResponse
from django.utils import timezone
from datetime import timedelta


import pandas as pd

from .models import WeatherData, AQIData
from .services.forecast_weather import *
from .services.aqi_utils import get_aqi_level

def index(request):

    city = request.GET.get("city", "Almaty")

    weather = WeatherData.objects.filter(
        city=city
    ).order_by('-created_at').first()

    aqi = AQIData.objects.filter(
        city=city
    ).order_by('-created_at').first()

    forecast = fetch_forecast(city)

    last_week = timezone.now() - timedelta(days=7)

    weather_qs = WeatherData.objects.filter(
        city=city,
        created_at__gte=last_week
    ).order_by('created_at')

    aqi_qs = AQIData.objects.filter(
        city=city,
        created_at__gte=last_week
    ).order_by('created_at')

    weekly_forecast = fetch_weekly_forecast(city=weather.city if weather else 'Almaty')

    meteogram = fetch_meteogram(city=weather.city if weather else 'Almaty')

    stats = {}

    if weather_qs.exists():
        df_weather = pd.DataFrame(list(weather_qs.values()))

        stats.update({
            "avg_temp": round(df_weather["temperature"].mean(), 1),
            "max_temp": df_weather["temperature"].max(),
            "min_temp": df_weather["temperature"].min(),
            "avg_humidity": round(df_weather["humidity"].mean(), 1),
        })

    if aqi_qs.exists():
        df_aqi = pd.DataFrame(list(aqi_qs.values()))

        stats.update({
            "avg_aqi": round(df_aqi["aqi"].mean(), 1),
            "max_aqi": df_aqi["aqi"].max(),
            "min_aqi": df_aqi["aqi"].min(),
        })

    warning = None

    if aqi:
        if aqi.aqi >= 4:
            warning = "🚨 Hazardous air quality"
        elif aqi.aqi == 3:
            warning = "⚠️ Moderate air quality"
        else:
            warning = "✅ Good air quality"

    context = {
        "city": city,

        "weather": weather,
        "aqi": aqi,

        "forecast_24h": forecast[:8] if forecast else [],
        "forecast_week": forecast if forecast else [],

        "warning": warning,
        "stats": stats,

        "weekly_forecast": weekly_forecast or [],

        "meteogram": meteogram or [],
    }

    return render(request, "weather_app/dashboard.html", context)


def dashboard_data(request):

    city = request.GET.get("city", "Almaty")

    weather = WeatherData.objects.filter(city=city).order_by('-created_at').first()
    aqi = AQIData.objects.filter(city=city).order_by('-created_at').first()

    hourly = fetch_forecast(city)
    weekly = fetch_weekly_forecast(city)
    meteogram = fetch_meteogram(city)

    last_week = timezone.now() - timedelta(days=7)

    aqi_qs = AQIData.objects.filter(
        city=city,
        created_at__gte=last_week
    ).order_by('created_at')

    aqi_chart = {
        "labels": [],
        "values": []
    }

    for item in aqi_qs:
        aqi_chart["labels"].append(
            item.created_at.strftime("%m-%d")
        )
        aqi_chart["values"].append(item.aqi)

    return JsonResponse({
        "city": city,

        "current": {
            "temperature": weather.temperature if weather else None,
            "humidity": weather.humidity if weather else None,
            "pressure": weather.pressure if weather else None,
            "wind_speed": weather.wind_speed if weather else None,
            "cloudiness": weather.cloudiness if weather else None,
            "description": weather.weather_description if weather else None,
        },

        "aqi": {
            "value": aqi.aqi if aqi else None,
            "pm25": aqi.pm25 if aqi else None,
            "pm10": aqi.pm10 if aqi else None,
        },

        "hourly_forecast": hourly or [],
        "weekly_forecast": weekly or [],
        "meteogram": meteogram or {},
        "aqi_chart": aqi_chart
    })


def aqi_chart(request):
    last_week = timezone.now() - timedelta(days=7)

    aqi_qs = AQIData.objects.filter(
        created_at__gte=last_week
    ).order_by('created_at')

    labels = []
    values = []

    for item in aqi_qs:
        labels.append(
            item.created_at.strftime("%m-%d")
        )
        values.append({
            "value": item.aqi,
            "level": get_aqi_level(item.aqi),
        })

    return JsonResponse({
        "labels": labels,
        "values": values
    })