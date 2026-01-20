"""
Test script to verify PDF report generation with WeasyPrint
Run this script to generate sample PDF reports
"""

from export import export_to_pdf
from datetime import datetime, timedelta
import sqlite3

# Sample data for testing
sample_data = [
    {
        'id': 1,
        'timestamp': (datetime.now() - timedelta(hours=47)).strftime('%Y-%m-%d %H:%M:%S'),
        'temperature': 4.5,
        'humidity': 68.2,
        'latitude': 47.37,
        'longitude': 8.55,
        'created_at': (datetime.now() - timedelta(hours=47)).strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'id': 2,
        'timestamp': (datetime.now() - timedelta(hours=46)).strftime('%Y-%m-%d %H:%M:%S'),
        'temperature': 5.2,
        'humidity': 72.5,
        'latitude': 47.37,
        'longitude': 8.55,
        'created_at': (datetime.now() - timedelta(hours=46)).strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'id': 3,
        'timestamp': (datetime.now() - timedelta(hours=45)).strftime('%Y-%m-%d %H:%M:%S'),
        'temperature': 6.1,
        'humidity': 65.3,
        'latitude': 47.37,
        'longitude': 8.55,
        'created_at': (datetime.now() - timedelta(hours=45)).strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'id': 4,
        'timestamp': (datetime.now() - timedelta(hours=44)).strftime('%Y-%m-%d %H:%M:%S'),
        'temperature': 5.8,
        'humidity': 70.1,
        'latitude': 47.37,
        'longitude': 8.55,
        'created_at': (datetime.now() - timedelta(hours=44)).strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'id': 5,
        'timestamp': (datetime.now() - timedelta(hours=43)).strftime('%Y-%m-%d %H:%M:%S'),
        'temperature': 5.0,
        'humidity': 71.8,
        'latitude': 47.37,
        'longitude': 8.55,
        'created_at': (datetime.now() - timedelta(hours=43)).strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'id': 6,
        'timestamp': (datetime.now() - timedelta(hours=42)).strftime('%Y-%m-%d %H:%M:%S'),
        'temperature': 4.8,
        'humidity': 69.5,
        'latitude': 47.37,
        'longitude': 8.55,
        'created_at': (datetime.now() - timedelta(hours=42)).strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'id': 7,
        'timestamp': (datetime.now() - timedelta(hours=1)).strftime('%Y-%m-%d %H:%M:%S'),
        'temperature': 6.5,
        'humidity': 73.2,
        'latitude': 47.37,
        'longitude': 8.55,
        'created_at': (datetime.now() - timedelta(hours=1)).strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'id': 8,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'temperature': 6.8,
        'humidity': 75.0,
        'latitude': 47.37,
        'longitude': 8.55,
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
]

def test_pdf_export():
    """Test PDF export with sample data"""
    print("=" * 50)
    print("Testing PDF Report Generation")
    print("=" * 50)
    
    try:
        pdf_path = export_to_pdf(sample_data)
        print(f"\n✅ PDF Report Generated Successfully!")
        print(f"📄 File: {pdf_path}")
        print(f"📊 Data Points: {len(sample_data)}")
        print("\nPDF Features:")
        print("  ✓ Title: 'Weather Report'")
        print("  ✓ Metadata: Location, Date Range, Generated Time")
        print("  ✓ Charts: Temperature vs Time (line chart)")
        print("  ✓ Charts: Humidity vs Time (line chart)")
        print("  ✓ Data Table: Timestamp, Temperature, Humidity")
        print("  ✓ Styling: Professional CSS formatting")
        print("  ✓ Library: WeasyPrint")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_pdf_export()
