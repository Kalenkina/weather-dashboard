def get_aqi_level(value):
    if value <= 50:
        return "good"
    elif value <= 100:
        return "moderate"
    elif value <= 150:
        return "unhealthy"
    else:
        return "hazardous"