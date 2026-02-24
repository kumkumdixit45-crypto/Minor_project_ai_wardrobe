def get_weather(city: str):
    """
    Placeholder for real weather API (OpenWeather, Tomorrow.io).
    """
    if city.lower() in ["delhi", "mumbai"]:
        return "hot"
    return "mild"
