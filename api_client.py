import requests
from datetime import datetime, timedelta
from typing import Dict, Tuple

BASE_URL = "https://api.open-meteo.com/v1/forecast"

def fetch_weather_data(latitude: float, longitude: float) -> Dict:
    """
    Fetch weather data from Open-Meteo API
    
    Args:
        latitude: Location latitude
        longitude: Location longitude
    
    Returns:
        Dictionary with temperature and humidity data
    """
    try:
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m",
            "hourly": "temperature_2m,relative_humidity_2m",
            "timezone": "UTC"
        }
        
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        
        data = response.json()
        
        if "hourly" in data:
            return {
                "status": "success",
                "data": data,
                "latitude": latitude,
                "longitude": longitude
            }
        else:
            return {
                "status": "error",
                "message": "No hourly data found"
            }
            
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": str(e)
        }

def get_latest_weather(latitude: float, longitude: float) -> Tuple[float, float]:
    """
    Get the latest temperature and humidity values
    
    Args:
        latitude: Location latitude
        longitude: Location longitude
    
    Returns:
        Tuple of (temperature, humidity)
    """
    result = fetch_weather_data(latitude, longitude)
    
    if result["status"] == "success":
        hourly = result["data"]["hourly"]
        
        # Get the last available values
        if hourly["time"] and hourly["temperature_2m"] and hourly["relative_humidity_2m"]:
            temperature = hourly["temperature_2m"][-1]
            humidity = hourly["relative_humidity_2m"][-1]
            
            return temperature, humidity
    
    return None, None
