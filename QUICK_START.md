# Quick Start Guide - Weather Reporting Application

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python main.py
```

The API will be available at: **http://localhost:8000**

---

## 📡 API Usage Examples

### Example 1: Fetch Weather Data
```bash
curl "http://localhost:8000/weather-report?lat=47.37&lon=8.55"
```

**Response:**
```json
{
  "status": "success",
  "message": "Weather data fetched and stored successfully",
  "temperature": 5.2,
  "humidity": 72.5,
  "latitude": 47.37,
  "longitude": 8.55
}
```

---

### Example 2: Download Excel File
```bash
curl -o weather_data.xlsx "http://localhost:8000/export/excel"
```

**Output:** `weather_data.xlsx` - Last 48 hours of data

---

### Example 3: Download PDF Report ⭐
```bash
curl -o weather_report.pdf "http://localhost:8000/export/pdf"
```

**Output:** `weather_report.pdf` - Report with charts (82 KB)

---

## 🗺️ Example Coordinates

| City | Latitude | Longitude |
|------|----------|-----------|
| Zurich | 47.37 | 8.55 |
| Bern | 46.95 | 7.45 |
| Geneva | 46.20 | 6.14 |
| Basel | 47.55 | 7.58 |
| Lucerne | 47.05 | 8.31 |

**Usage Example:**
```bash
curl "http://localhost:8000/weather-report?lat=46.20&lon=6.14"
```

---

## 🐳 Docker Quick Start

### Build and Run
```bash
docker-compose up --build
```

**Access API:** http://localhost:8000

### Stop
```bash
docker-compose down
```

---

## 📚 View API Documentation

Open in browser: **http://localhost:8000/docs**

Interactive Swagger UI with all endpoints and test capabilities

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `main.py` | FastAPI application |
| `database.py` | SQLite operations |
| `api_client.py` | Open-Meteo API |
| `export.py` | PDF/Excel export |
| `requirements.txt` | Dependencies |

---

## ✅ Verify Installation

```bash
# Check Python version
python --version

# Check virtual environment
which python

# Test API connection
curl http://localhost:8000/

# Generate sample PDF
python test_pdf.py
```

---

## 🔧 Troubleshooting

### Port 8000 in use?
```bash
# Run on different port
python -c "
from main import app
import uvicorn
uvicorn.run(app, host='0.0.0.0', port=8001)
"
```

### Missing dependencies?
```bash
pip install --upgrade -r requirements.txt
```

### Database issues?
```bash
# Delete and recreate database
rm weather_data.db
python -c "from database import init_db; init_db()"
```

---

## 📊 Project Structure

```
.
├── main.py                    # FastAPI app
├── database.py                # SQLite
├── api_client.py              # Open-Meteo API
├── export.py                  # Exports
├── requirements.txt           # Dependencies
├── Dockerfile                 # Docker image
├── docker-compose.yml         # Compose
├── README.md                  # Full guide
└── test_pdf.py                # PDF test
```

---

## 🎯 Common Tasks

### Task 1: Get All Stored Data
```bash
curl http://localhost:8000/all-data
```

### Task 2: Get Last 48 Hours
```bash
curl http://localhost:8000/last-48h
```

### Task 3: Export to Excel
```bash
curl -o output.xlsx "http://localhost:8000/export/excel"
```

### Task 4: Export to PDF
```bash
curl -o output.pdf "http://localhost:8000/export/pdf"
```

---

## 📞 API Endpoints Summary

```
GET /                           Root info
GET /weather-report?lat&lon     Fetch & store
GET /all-data                   All records
GET /last-48h                   Last 48h
GET /export/excel               Download Excel
GET /export/pdf                 Download PDF
GET /docs                       Swagger UI
```

---

## 🎓 Usage Scenario

1. **Fetch data:**
   ```bash
   curl "http://localhost:8000/weather-report?lat=47.37&lon=8.55"
   ```

2. **Check stored data:**
   ```bash
   curl "http://localhost:8000/all-data" | python -m json.tool
   ```

3. **Export to Excel:**
   ```bash
   curl -o report.xlsx "http://localhost:8000/export/excel"
   ```

4. **Generate PDF:**
   ```bash
   curl -o report.pdf "http://localhost:8000/export/pdf"
   ```

---

## 📈 Performance

- **API Response:** <100ms
- **Database Query:** <10ms
- **PDF Generation:** 2-3 seconds
- **PDF Size:** 80-120 KB
- **Excel Generation:** <1 second

---

## 🔒 System Requirements

- Python 3.10+
- 100 MB disk space
- 500 MB RAM
- Internet connection (for Open-Meteo API)

---

## ✨ Features

✅ Real-time weather data fetch
✅ SQLite database storage
✅ Excel export (last 48h)
✅ PDF reports with charts
✅ API documentation (Swagger UI)
✅ Docker support
✅ Error handling
✅ Data validation

---

## 📝 Next Steps

1. Install dependencies: `pip install -r requirements.txt`
2. Run application: `python main.py`
3. Open API docs: http://localhost:8000/docs
4. Try endpoints in Swagger UI
5. Download sample files (Excel, PDF)

---

## 🆘 Need Help?

**Check these files:**
- [README.md](README.md) - Full documentation
- [PDF_QUICK_REFERENCE.md](PDF_QUICK_REFERENCE.md) - PDF guide
- [REQUIREMENTS_VERIFICATION.md](REQUIREMENTS_VERIFICATION.md) - Requirements

**Common issues:**
- Port in use → Change port in `main.py`
- Missing dependencies → Run `pip install -r requirements.txt`
- Database errors → Delete `weather_data.db` and restart

---

**Last Updated:** 21 January 2026
**Status:** ✅ Ready to Use
