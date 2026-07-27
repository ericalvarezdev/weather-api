import requests

BASE_URL = "https://wttr.in"

def get_weather(city: str):
    url = f"{BASE_URL}/{city}?format=j1"

    response = requests.get(url)

    if response.status_code != 200:
        return {"error": "Weather service unavailable"}

    data = response.json()

    current = data["current_condition"][0]

    return {
        "city": city,
        "temperature": current["temp_C"],
        "humidity": current["humidity"],
        "description": current["weatherDesc"][0]["value"]
    }