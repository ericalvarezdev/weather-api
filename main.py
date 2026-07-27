from fastapi import FastAPI
from weather import get_weather

app = FastAPI(
    title="Weather API",
    description="Simple API to get current weather.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Weather API is running!"
    }

@app.get("/weather/{city}")
def weather(city: str):
    return get_weather(city)