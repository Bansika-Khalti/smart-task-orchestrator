def get_weather(city):
    if not city:
        return "Invalid city"

    mock_data = {
        "kathmandu": "Sunny",
        "pokhara": "Rainy",
        "delhi": "Hot"
    }

    return mock_data.get(city.lower().strip(), "Weather data not available")