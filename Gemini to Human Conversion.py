import csv
from datetime import datetime
import os
import sqlite3
from timeit import repeat

#Global Variables

empty_cell = ("","-")
read_headers = ("timetable","in","out")
db_path = "timetable.db"
connect = sqlite3.connect(db_path)
SQL_input = connect.cursor()

#True/False Variables

header_found = False
timings = False
skipped = True
route_valid = False

#Dictionary of bus timetables

available_routes = {
    "6": ["newcastle", "lanchester"],
    "8": ["stanley", "sunderland"],
    "10": ["newcastle", "hexham"] ,
    "21": ["newcastle", "brandon"] ,
    "27": ["newcastle", "south_shields"] ,
    "28": ["newcastle", "chester_le_street"] ,
    "29": ["newcastle", "chester_le_street"] ,
    "53": ["newcastle"] ,
    "54": ["newcastle"] ,
    "56": ["newcastle", "sunderland"] ,
    "78": ["consett", "sunderland"] ,
    "82": ["queen_elizabeth_hospital", "waterview_park"] ,
    "701": ["clanny_house", "st_peters_campus"],
    "Q3": ["wallsend", "brunton_park"] ,
    "X1": ["newcastle", "peterlee"] ,
    "X15":["durham", "consett"] ,
    "X21":["newcastle", "west_auckland"] ,
    "X32":["newcastle", "consett"] ,

    "44": ["newcastle", "dinnington"],
    "X12":["newcastle", "middlesbrough"] ,

    "1": ["slatyford", "buddle_road"],
    "11":["chapel_house", "west_denton"] ,
    "22":["throckley", "cobalt_business_park"] ,
    "30":["fenham", "montagu_estate"] ,
    "62":["throckley", "killingworth"] ,
    "E2":["south_shields", "sunderland"] ,
    "X24":["newcastle", "sunderland"]
}

# Makes an SQL Table for the Timetable

def database_setup(SQL_input):
    SQL_input.executescript(
        "CREATE TABLE IF NOT EXISTS line_information ("
        "line_no TEXT NOT NULL,"
        "direction TEXT NOT NULL,"
        "PRIMARY KEY(line_no, direction)"
        ");"
    )

    for routes in available_routes:
        for items in available_routes[routes]:
            SQL_table_name = items + "_" + routes

            SQL_input.execute(
                "CREATE TABLE IF NOT EXISTS " + SQL_table_name + " ("
                    "line_no TEXT NOT NULL,"
                    "direction TEXT NOT NULL, "
                    "stop_name TEXT NOT NULL,"
                    "arrival_time TEXT NOT NULL,"
                    "departure_time TEXT NOT NULL,"
                    "PRIMARY KEY (stop_name)"
                ")"
            )
    connect.commit()

# Ensures that there is a timetable that matches the users description

def route_valid_check(selected_route, direction):
    if selected_route in available_routes:
        if direction in available_routes[selected_route]:
            main_program()
        else:
            print("Route not found, please try again.")
            initial_input()
    else:
        print("Route not found, please try again.")
        initial_input()

def main_program():
    print("main_program_place_holder")

def initial_input():
    run = True
    while run == True:
        option = input("Please enter View, Modify or Exit: ")
        option = option.strip().lower()
        if option == "view" or option == "modify":
            selected_route = input("Please enter the route to "+option+": ").strip().upper()
            direction = input("Please enter the direction: ").strip().lower()
            direction = direction.replace(" ","_").replace("-", "_")
            run = False
            route_valid_check(selected_route, direction)
            return option, selected_route, direction
        elif option == "exit":
            print("program has terminated")
            quit()
        else:
            print("Invalid option")

def load_timetables(available_routes):
    rows_to_insert = 0
    for routes in available_routes:
        for items in available_routes[routes]:
            file = routes + " TimeTable - " + items + ".csv"
            SQL_table_name = items + "_" + routes
            if not os.path.exists(file):
                print(file + " not found")
                continue

            SQL_input.execute(
                "INSERT OR IGNORE INTO line_information (line_no, direction)"
                " VALUES (?, ?)",
                (routes, items),
            )

            with open(file, "r") as timetable:
                read = list(csv.reader((timetable)))

                extra_row = []
                for rows in read[2:]:

                    stop_name = rows[1]

                    time = []
                    for cell in rows[3:]:
                        if cell not in empty_cell:
                            time.append(cell)

                    if len(time) < 3:
                        continue

                    arrival_time = time[0]
                    departure_time = time[1]
                    extra_row.append((routes, items, stop_name, arrival_time, departure_time))

                SQL_input.executemany(
                    "INSERT OR IGNORE INTO " + SQL_table_name + " (line_no, direction, stop_name, arrival_time, departure_time)"
                    " VALUES (?, ?, ?, ?, ?)",
                    extra_row,
                )
                rows_to_insert += len (extra_row)
                print("Files Loaded from " + file)

        connect.commit()
    print("Files Loaded")

  #          try:
  #              SQL_input.execute("INSERT INTO Timetable() VALUES (?,?,?,?)")
  #          except FileNotFoundError:


  #          try:
  #              with open(routes + " TimeTable - " + items + ".csv") as timetable:
  #                  timetable_list = list(csv.reader(timetable))
  #                  print("Loaded")
  #          except FileNotFoundError:
  #              print(file  + " not found.")

database_setup(SQL_input)
load_timetables(available_routes)
initial_input()