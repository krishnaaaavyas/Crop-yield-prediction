import httpx
from config import WEATHER_API_KEY

BASE_URL = "https://api.farmonaut.com/weather"

async def get_weather(location: str, date: str):
    params = {
        "apikey": WEATHER_API_KEY,
        "location": location,
        "date": date,
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()
