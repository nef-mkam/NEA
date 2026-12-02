import csv
import os
import sqlite3

conn = sqlite3.connect('timetable.db')
cursor = conn.cursor()
db_path = "timetable.db"
readable_headers = {"timetable", "in", "out"}
header_found = False
timings = False
stops_found = False
cell_row = 0
selected_route = ""
available_route = ["6","8","10","21","27","28","29","53","54","56","78","82","701","Q3","X1","X15","X21","X32","44","X12","1","11","22","30","62","E2","X24"]

Timetable_6_Newcastle = " Timetable - Newcastle .csv"
Timetable_8_Stanley = " Timetable - Newcastle .csv"
Timetable_10_Newcastle = " Timetable - Newcastle .csv"
Timetable_21_Newcastle = " Timetable - Newcastle .csv"
Timetable_27_Newcastle = " Timetable - Newcastle .csv"
Timetable_28_Newcastle = " Timetable - Newcastle .csv"
Timetable_29_Newcastle = " Timetable - Newcastle .csv"
Timetable_53_Newcastle = " Timetable - Newcastle .csv"
Timetable_54_Newcastle = " Timetable - Newcastle .csv"
Timetable_56_Newcastle = " Timetable - Newcastle .csv"
Timetable_78_Consett = " Timetable - Newcastle .csv"
Timetable_82_Queen_Elizabeth_Hospital = " Timetable - Newcastle .csv"
Timetable_701_Clanny_House = " Timetable - Newcastle .csv"
Timetable_Q3_Wallsend = " Timetable - Newcastle .csv"
Timetable_X1_Newcastle = " Timetable - Newcastle .csv"
Timetable_X15_Durham = " Timetable - Newcastle .csv"
Timetable_X21_Newcastle = " Timetable - Newcastle .csv"
Timetable_X32_Newcastle = " Timetable - Newcastle .csv"
Timetable_44_Newcastle = " Timetable - Newcastle .csv"
Timetable_X12_Newcastle = " Timetable - Newcastle .csv"
Timetable_1_Slatyford = " Timetable - Newcastle .csv"
Timetable_11_Chapel_House = " Timetable - Newcastle .csv"
Timetable_22_Throckley = " Timetable - Newcastle .csv"
Timetable_30_Fenham = " Timetable - Newcastle .csv"
Timetable_62_Throckley = " Timetable - Newcastle .csv"
Timetable_E2_South_Shields = " Timetable - Newcastle .csv"
Timetable_X24_Newcastle = " Timetable - Newcastle .csv"
 = " Timetable - Newcastle .csv"
Timetable_6_Lanchester = " Timetable - Newcastle .csv"
Timetable_8_Sunderland = " Timetable - Newcastle .csv"
Timetable_10_Hexham = " Timetable - Newcastle .csv"
Timetable_21_Brandon = " Timetable - Newcastle .csv"
Timetable_27_South_Shields = " Timetable - Newcastle .csv"
Timetable_28_Chester-le-Street = " Timetable - Newcastle .csv"
Timetable_29_Chester-le-Street = " Timetable - Newcastle .csv"
Timetable_56_Sunderland = " Timetable - Newcastle .csv"
Timetable_78_Sunderland = " Timetable - Newcastle .csv"
Timetable_82_Waterview_Park = " Timetable - Newcastle .csv"
Timetable_701_St_Peters_Campus = " Timetable - Newcastle .csv"
Timetable_Q3_Brunton_Park = " Timetable - Newcastle .csv"
Timetable_X1_Peterlee = " Timetable - Newcastle .csv"
Timetable_X15_Consett = " Timetable - Newcastle .csv"
Timetable_X21_West_Auckland = " Timetable - Newcastle .csv"
Timetable_X32_Consett = " Timetable - Newcastle .csv"
Timetable_44_Dinnington = " Timetable - Newcastle .csv"
Timetable_X12_Middlesbrough = " Timetable - Newcastle .csv"
Timetable_1_Buddle_Road = " Timetable - Newcastle .csv"
Timetable_11_West_Denton = " Timetable - Newcastle .csv"
Timetable_22_Cobalt_Business_Park = " Timetable - Newcastle .csv"
Timetable_30_Montagu_Estate = " Timetable - Newcastle .csv"
Timetable_62_Killingworth = " Timetable - Newcastle .csv"
Timetable_E2_Sunderland = " Timetable - Newcastle .csv"
Timetable_X24_Sunderland = " Timetable - Newcastle .csv"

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

with open("21 TimeTable - Newcastle Weekdays.csv") as timetable_21:
    timetable_21_list = list(csv.reader(timetable_21))

with open("78 Timetable - Consett.csv") as timetable_78:
    timetable_78_list = list(csv.reader(timetable_78))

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
            PRIMARY KEY (line_no)
        );
        """)

def stop_implementation():
    with open(selected_route) as stop_information:
    row = 2
    while stops_found == False:






def valid_headers(row):
    for header in row[1:]:
        for
            value = header.strip().lower()
            if value in readable_headers:
                return True
                cell_row = header
        return False
        timetable_calculation()

#def timetable_calculation():
#    while valid_headers == True:
#        print (timetable_21[cell_row][3])
#        print("True")
#    else:
#        print("False")

valid_headers(cell_row)
def timetable_calculation():
    timetable_comparison = []
    in_times = []
    out_times = []
    timetabledata = []
    while header_found == True:
        timetable_comparison + 1 =

selected_route = input("Enter the route you want to modify")
direction = input("Where does this bus usually terminate on the longest journey")
x = 0

def valid_route():
    while route_found == False:
        if selected_route == available_route[x]:
            with open(selected_route + " Timetable - " + direction + ".csv") as active_route:

        else:
            x += 1

