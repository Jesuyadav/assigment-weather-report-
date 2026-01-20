# Weather Report API

A FastAPI-based weather reporting application that fetches real-time weather data from the Open-Meteo API, stores it in SQLite, and generates professional Excel and PDF reports with visualizations.

## 🌟 Features

- **Real-time Weather Data**: Fetch current and hourly weather data using Open-Meteo API
- **Database Storage**: Store weather data in SQLite for historical tracking
- **Excel Export**: Generate formatted Excel files with weather data
- **PDF Reports**: Create professional PDF reports with charts and metadata
- **Interactive API Documentation**: Built-in Swagger UI and ReDoc
- **REST Endpoints**: Easy-to-use REST API for all operations
- **Docker Support**: Containerized deployment with Docker and Docker Compose

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Jesuyadav/weather-report-api.git
cd weather-report-api
```

2. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Running Locally

**Start the server:**
```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

The API will be available at: **http://localhost:8000**

### API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📡 API Endpoints

### 1. Get Weather Report
Fetch weather data for specified coordinates and store in database.

```bash
curl "http://localhost:8000/weather-report?lat=46.95&lon=7.45"
```

**Response:**
```json
{
  "status": "success",
  "message": "Weather data stored successfully",
  "temperature": -0.8,
  "humidity": 99,
  "latitude": 46.95,
  "longitude": 7.45
}
```

### 2. Get All Data
Retrieve all stored weather data.

```bash
curl "http://localhost:8000/all-data"
```

### 3. Get Last 48 Hours
Get weather data from the past 48 hours.

```bash
curl "http://localhost:8000/last-48h"
```

### 4. Export to Excel
Download weather data as an Excel file.

```bash
curl "http://localhost:8000/export/excel" -o weather_data.xlsx
```

### 5. Export to PDF
Download weather data as a PDF report with charts.

```bash
curl "http://localhost:8000/export/pdf" -o weather_report.pdf
```

## 🏗️ Project Structure

```
weather-report-api/
├── main.py                 # FastAPI application & endpoints
├── database.py             # SQLite database operations
├── api_client.py           # Open-Meteo API integration
├── export.py               # Excel & PDF export functions
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker configuration
├── docker-compose.yml      # Docker Compose configuration
├── .gitignore             # Git ignore file
└── README.md              # This file
```

## 📦 Dependencies

### Core Libraries
- **fastapi** - Web framework for building APIs
- **uvicorn** - ASGI server
- **pandas** - Data manipulation and analysis
- **openpyxl** - Excel file generation
- **matplotlib** - Data visualization
- **reportlab** - PDF generation
- **requests** - HTTP library for API calls
- **sqlalchemy** - SQL toolkit (optional ORM support)

### Weather Data
- **Open-Meteo API** - Free weather data API (no authentication required)

## 🐳 Docker Deployment

### Using Docker Compose

```bash
docker-compose up --build
```

The API will run on http://localhost:8000

### Manual Docker

```bash
# Build image
docker build -t weather-api .

# Run container
docker run -p 8000:8000 weather-api
```

## 📊 Database Schema

**weather_data table:**
```sql
CREATE TABLE weather_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    temperature REAL,
    humidity REAL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

## 🔍 Example Usage

### Python Script
```python
import requests

# Fetch weather for Bern, Switzerland
response = requests.get(
    "http://localhost:8000/weather-report",
    params={"lat": 46.95, "lon": 7.45}
)
print(response.json())

# Export to PDF
pdf_response = requests.get("http://localhost:8000/export/pdf")
with open("weather_report.pdf", "wb") as f:
    f.write(pdf_response.content)
```

### Using cURL
```bash
# Get weather data
curl "http://localhost:8000/weather-report?lat=46.95&lon=7.45"

# Get last 48 hours
curl "http://localhost:8000/last-48h" | jq

# Download Excel
curl "http://localhost:8000/export/excel" -o weather.xlsx

# Download PDF
curl "http://localhost:8000/export/pdf" -o weather.pdf
```

## 🎯 Supported Coordinates

You can use any latitude/longitude coordinates. Example locations:

- **Bern, Switzerland**: lat=46.95, lon=7.45
- **New York, USA**: lat=40.71, lon=-74.01
- **London, UK**: lat=51.51, lon=-0.13
- **Tokyo, Japan**: lat=35.68, lon=139.69
- **Sydney, Australia**: lat=-33.87, lon=151.21

## 📝 Configuration

Environment variables (optional):
```bash
HOST=127.0.0.1
PORT=8000
DATABASE_PATH=weather_data.db
```

## 🛠️ Development

### Run in development mode with auto-reload:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Generate requirements.txt:
```bash
pip freeze > requirements.txt
```

## 📤 Output Files

Generated files are stored in the project directory:
- `weather_data.xlsx` - Excel export
- `weather_report.pdf` - PDF report with charts
- `weather_data.db` - SQLite database

## ⚙️ PDF Report Features

The generated PDF includes:
- **Title & Metadata**: Report header with timestamp and location
- **Temperature Chart**: Line graph showing temperature trends (red line)
- **Humidity Chart**: Line graph showing humidity levels (blue line)
- **Data Table**: Formatted table with all weather records
- **Professional Styling**: Blue (#1f77b4) theme throughout

## 🐛 Troubleshooting

### Port 8000 already in use
```bash
lsof -i :8000
kill -9 <PID>
```

### Module not found errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### PDF generation issues
The app automatically falls back to ReportLab if WeasyPrint isn't available.

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

**Jesica Yadav**
- GitHub: [@Jesuyadav](https://github.com/Jesuyadav)

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📞 Support

For issues and questions, please open an issue on GitHub.

---

**Last Updated:** January 21, 2026  
**Status:** ✅ Production Ready
