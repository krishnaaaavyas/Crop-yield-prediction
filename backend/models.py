from pydantic import BaseModel, Field
from typing import Optional

class CropYieldRecord(BaseModel):
    state: str
    district: str
    crop: str
    year: int
    area: float
    production: float
    yield_per_hectare: Optional[float] = Field(None, alias='yield')

class WeatherRecord(BaseModel):
    location: str
    date: str  # YYYY-MM-DD
    temperature: float
    rainfall: float
    humidity: float

class SoilRecord(BaseModel):
    location: str
    date: str
    pH: float
    nitrogen: float
    phosphorus: float
    potassium: float
    moisture: Optional[float]
