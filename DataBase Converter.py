import csv
import sqlite3

conn = sqlite3.connect('timetable.db')
cursor = conn.cursor()
db_path = "timetable.db"
readable_headers = {"timetable", "in", "out"}
timings = False
cell_row = 0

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

with open("21 TimeTable - Newcastle Weekdays.csv") as timetable_21:
    timetable_21_list = list(csv.reader(timetable_21))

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

def valid_headers(row):
    for header in row[1:]:
        value = header.strip().lower()
        if value in readable_headers:
            return True
            cell_row = header
    return False
    timetable_calculation()

def timetable_calculation():
    while valid_headers == True:
        print (timetable_21[cell_row][3])
        print("True")
    else:
        print("False")

valid_headers(row)
