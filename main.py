from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional
import os

from database import init_db, insert_weather_data, get_all_weather_data, get_last_48_hours_data
from api_client import get_latest_weather
from export import export_to_excel, export_to_pdf

# Initialize FastAPI app
app = FastAPI(
    title="Weather Report API",
    description="Fetch weather data and generate reports",
    version="1.0.0"
)

# Initialize database
init_db()

# Pydantic models
class WeatherRequest(BaseModel):
    latitude: float = Query(..., description="Location latitude")
    longitude: float = Query(..., description="Location longitude")

class WeatherData(BaseModel):
    id: int
    timestamp: str
    latitude: float
    longitude: float
    temperature: float
    humidity: float
    created_at: str

class WeatherResponse(BaseModel):
    status: str
    message: str
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Weather Report API",
        "endpoints": {
            "weather-report": "GET /weather-report?lat={lat}&lon={lon}",
            "all-data": "GET /all-data",
            "export-excel": "GET /export/excel",
            "export-pdf": "GET /export/pdf"
        }
    }

@app.get("/weather-report", response_model=WeatherResponse)
async def weather_report(
    lat: float = Query(..., alias="lat", description="Latitude"),
    lon: float = Query(..., alias="lon", description="Longitude")
):
    """
    Get current weather report for specified coordinates
    Fetches data from Open-Meteo API and stores in SQLite database
    
    Parameters:
    - lat: Latitude coordinate
    - lon: Longitude coordinate
    
    Returns:
    - Temperature and humidity data
    """
    try:
        # Fetch weather data from API
        temperature, humidity = get_latest_weather(lat, lon)
        
        if temperature is None or humidity is None:
            raise HTTPException(
                status_code=400,
                detail="Could not fetch weather data from API"
            )
        
        # Store in database
        insert_weather_data(lat, lon, temperature, humidity)
        
        return {
            "status": "success",
            "message": "Weather data fetched and stored successfully",
            "temperature": temperature,
            "humidity": humidity,
            "latitude": lat,
            "longitude": lon
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching weather data: {str(e)}"
        )

@app.get("/all-data")
async def get_all_data():
    """Get all weather data stored in database"""
    try:
        data = get_all_weather_data()
        return {
            "status": "success",
            "count": len(data),
            "data": data
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving data: {str(e)}"
        )

@app.get("/last-48h")
async def get_last_48h():
    """Get weather data from last 48 hours"""
    try:
        data = get_last_48_hours_data()
        return {
            "status": "success",
            "count": len(data),
            "data": data
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving data: {str(e)}"
        )

@app.get("/export/excel")
async def export_excel():
    """Export last 48 hours of weather data to Excel file"""
    try:
        data = get_last_48_hours_data()
        
        if not data:
            raise HTTPException(
                status_code=404,
                detail="No data available to export"
            )
        
        file_path = export_to_excel(data)
        
        return FileResponse(
            path=file_path,
            filename="weather_data.xlsx",
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error exporting to Excel: {str(e)}"
        )

@app.get("/export/pdf")
async def export_pdf():
    """Export weather data with chart to PDF"""
    try:
        data = get_last_48_hours_data()
        
        if not data:
            raise HTTPException(
                status_code=404,
                detail="No data available to export"
            )
        
        file_path = export_to_pdf(data)
        
        return FileResponse(
            path=file_path,
            filename="weather_report.pdf",
            media_type="application/pdf"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error exporting to PDF: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
