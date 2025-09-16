import httpx
from config import SOIL_API_KEY

BASE_URL = "https://api.getambee.com/soil"

async def get_soil_data(latitude: float, longitude: float, date: str):
    headers = {"x-api-key": SOIL_API_KEY}
    params = {"lat": latitude, "lng": longitude, "date": date}
    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL, params=params, headers=headers)
        response.raise_for_status()
        return response.json()
