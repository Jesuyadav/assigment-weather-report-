import sqlite3
from datetime import datetime
from typing import List, Tuple

DATABASE_PATH = "weather_data.db"

def init_db():
    """Initialize SQLite database with weather table"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            temperature REAL,
            humidity REAL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def insert_weather_data(latitude: float, longitude: float, temperature: float, humidity: float):
    """Insert weather data into database"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO weather_data (latitude, longitude, temperature, humidity)
        VALUES (?, ?, ?, ?)
    ''', (latitude, longitude, temperature, humidity))
    
    conn.commit()
    conn.close()

def get_all_weather_data() -> List[dict]:
    """Get all weather data from database"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM weather_data ORDER BY timestamp DESC
    ''')
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]

def get_last_48_hours_data() -> List[dict]:
    """Get weather data from last 48 hours"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM weather_data 
        WHERE created_at >= datetime('now', '-2 days')
        ORDER BY timestamp DESC
    ''')
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]
