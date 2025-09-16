from fastapi import FastAPI, HTTPException
from database import db
from api_clients import weather_api, soil_api
from models import WeatherRecord, SoilRecord

app = FastAPI(title="Crop Yield Prediction API")

@app.get("/weather/{location}/{date}")
async def get_weather(location: str, date: str):
    try:
        data = await weather_api.get_weather(location, date)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/soil/{lat}/{lng}/{date}")
async def get_soil(lat: float, lng: float, date: str):
    try:
        data = await soil_api.get_soil_data(lat, lng, date)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
