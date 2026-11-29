import csv
import os
import sqlite3

db_path = "timetable.db"

routes = [
    {
        "file": "21 Timetable - Newcastle Weekdays.csv",
        "line_no": "21",
        "direction": "Newcastle",
        "company": "Go North East",
    },
    {
        "file": "78 Timetable - Consett.csv",
        "line_no": "78",
        "direction": "Consett",
        "company": "Go North East"
    }
]

readable_headers = {"timetable", "in", "out"}
def database_settup(cursor):
    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS line_information (
        line_no TEXT PRIMARY KEY,
        direction TEXT,
        company TEXT,
    );
    
    CREATE TABLE IF NOT EXISTS stop_information
        line_no TEXT NOT NULL,
        stop_name TEXT NOT NULL,
        arrival_time TEXT NOT NULL,
        departure_time TEXT NOT NULL,
        PRIMARY KEY (line_no, direction)
    );
    """)

def valid_headers(row):
    for header in row[1:]:
        value = header.strip().lower()
        if value in readable_headers:
            return True
    return False


