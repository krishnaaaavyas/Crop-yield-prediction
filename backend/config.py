import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "crop_yield_db")

# API Keys for external services
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
SOIL_API_KEY = os.getenv("SOIL_API_KEY")
CROP_API_KEY = os.getenv("CROP_API_KEY")
