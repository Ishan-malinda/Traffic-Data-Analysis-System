# Author: Ishan Malindha Sovis
# Date: 24/11/2024
# Student ID: 20240750

import cw_d_e
traffic_data = {"elm": [], "hanley": []}
date=''

def main():
    # Creating a list for storing outcomes
    outcomes = [0] * 18  # Initialize a list with 18 elements to hold outcomes
    outcomes[12] = []  # List of times (hours) when vehicles were recorded at Elm Avenue/Rabbit Road.
    outcomes[15] = []  # List of times (hours) when vehicles were recorded at Hanley Highway/Westway.
    outcomes[16] = []  # List of times (hours) when bicycles were recorded.
    outcomes[17] = []  # List of times (hours) when rain was recorded
    global  date
    while True:
        file = validate_date_input()
        try:
            process_csv_data(file, outcomes)
            break
        except FileNotFoundError:
            print("\nFile Not Found or Misspelled File Name\nTry Again!\n")
        except Exception as e:
            print(f"\nError:- {e}\nTry Again!\n")
    display_outcomes(outcomes, file)  # Send the modified outcomes list for displaying
    save_results_to_file(outcomes, file)  # Save the outcome in a text file
    histogram_app = cw_d_e.HistogramApp(traffic_data, date)
    histogram_app.run()
    csv_processor = cw_d_e.MultiCSVProcessor(traffic_data, date, histogram_app)
    csv_processor.process_files()


# Task A: Input Validation
def validate_date_input():
    """
    This Function checks if the user inputs the date in the correct data type and its given range
    """
    global date
    leapYear = False
    MaxDays = 0
    while True:
        try:
            year = int(input("\nPlease enter the year of the survey in the format yyyy: "))
            if 2000 <= year <= 2024:
                # Check for leap year
                if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                    leapYear = True
                break
            else:
                print("Out of range - values must be in the range 2000 and 2024.")
        except ValueError:
            print("Integer required")

    while True:
        try:
            month = int(input("Please enter the month of the survey in the format mm: "))
            if 1 <= month <= 12:
                if month in [1, 3, 5, 7, 8, 10, 12]: 
                    MaxDays = 31 # Updating maxdate to 31 for months with 31 days
                elif month in [4, 6, 9, 11]:
                    MaxDays = 30 # Updating maxdate to 30 for months with 30 days
                else:
                    MaxDays = 29 if leapYear else 28 # Updating maxdate to 29 if Feb & leap year or 28 for only feb
                break
            else:
                print("Out of range - values must be in the range 1 and 12.")
        except ValueError:
            print("Integer required")

    while True:
        try:
            day = int(input("Please enter the day of the survey in the format dd: "))
            if 1 <= day <= MaxDays: # validating if day is in range
                break
            else:
                print(f"Out of range - values must be in the range 1 and {MaxDays}.")
        except ValueError:
            print("Integer required")

    date=f'{day:02d}/{month:02d}/{year}'
    return f"traffic_data{day:02d}{month:02d}{year}.csv"


# Task B: Processed Outcomes
def process_csv_data(file, outcomes):
    """
    Processes the CSV data for the selected date and extracts:
    - Total vehicles
    - Total trucks
    - Total electric vehicles
    - Two-wheeled vehicles, and other requested metrics
    """
    global traffic_data
    with open(f"{file}", 'r') as csvFile:
        next(csvFile) # Skips the header
        for line in csvFile:
            
            # Spliting the line
            row = line.strip().split(',') 
            
            # Total number of lines (vehicles) recorded in the dataset.
            outcomes[0] += 1 

            # Total number of trucks recorded.
            outcomes[1] += 1 if row[8] == 'Truck' else 0

            # Total number of electric vehicles recorded.
            outcomes[2] += 1 if row[9].lower() == 'true' else 0

            # Total number of two-wheeled vehicles recorded (e.g., scooters, bicycles, motorcycles).            
            outcomes[3] += 1 if row[8] in {'Scooter', 'Bicycle', 'Motorcycle'} else 0

            # Total number of buses leaving Elm Avenue/Rabbit Road heading North.
            outcomes[4] += 1 if row[0] == "Elm Avenue/Rabbit Road" and row[4] == "N" and row[8] == "Buss" else 0

            # Total number of vehicles passing through both junctions without turning left or right (going straight).            
            outcomes[5] += 1 if row[3] == row[4] else 0

            # List of times (hours) when bicycles were recorded.
            outcomes[16].append(row[2].split(':')[0].zfill(2)) if row[8] == "Bicycle" else None

            # Total number of vehicles recorded as exceeding the speed limit.
            outcomes[6] += 1 if int(row[7]) > int(row[6]) else 0

            # Total number of vehicles recorded at Elm Avenue/Rabbit Road junction.            
            outcomes[7] += 1 if row[0] == 'Elm Avenue/Rabbit Road' else 0

            # Total number of vehicles recorded at Hanley Highway/Westway junction.            
            outcomes[8] += 1 if row[0] == "Hanley Highway/Westway" else 0

            #Total number of scooters recorded at Elm Avenue/Rabbit Road.
            outcomes[9] += 1 if row[8] == "Scooter" and row[0] == 'Elm Avenue/Rabbit Road' else 0

            # List of times (hours) when vehicles were recorded at Hanley Highway/Westway.
            outcomes[15].append(row[2].split(':')[0].zfill(2)) if row[0] == "Hanley Highway/Westway" else None  

            # List of times (hours) when rain was recorded (heavy or light rain).
            outcomes[17].append(row[2].split(':')[0].zfill(2)) if row[5] in {"Heavy Rain", "Light Rain"} else None

            # List of times (hours) when vehicles were recorded at Elm Avenue/Rabbit Road.
            outcomes[12].append(row[2].split(':')[0].zfill(2)) if row[0] == "Elm Avenue/Rabbit Road" else None

    # Average number of bicycles per hour (calculated from outcomes[16]).
    outcomes[10] = round(len(outcomes[16]) / 24)  

    # Hour with the highest number of vehicles at Hanley Highway/Westway (most common hour in outcomes[15]).
    if outcomes[15]:
        outcomes[13] = max(outcomes[15], key=outcomes[15].count)
        # The highest number of vehicles recorded in a single hour at Hanley Highway/Westway.
        outcomes[11] = outcomes[15].count(outcomes[13])
    else:
        outcomes[13] = "N/A"
        outcomes[11] = 0

    # Total number of hours with recorded rainfall.
    unique_rain_hours = set(outcomes[17])
    outcomes[14] = len(unique_rain_hours)

    # Build traffic_data for histogram (always 24 entries, one per hour 00-23)
    for hour in range(24):
        hour_str = f"{hour:02d}"
        traffic_data["elm"].append(outcomes[12].count(hour_str))
        traffic_data["hanley"].append(outcomes[15].count(hour_str))


def display_outcomes(outcomes, file):
    """
    Displays the calculated outcomes in a clear and formatted way.
    """
    print("\n\t TRAFFIC DATA ANALYSIS")
    print("\t" + "-" * (len("TRAFFIC DATA ANALYSIS") + 2))
    print("\nData file selected: ", file)
    print("The total number of vehicles recorded for this date is", outcomes[0])
    print("The total number of trucks recorded for this date is", outcomes[1])
    print("The total number of electric vehicles for this date is", outcomes[2])
    print("The total number of two-wheeled vehicles for this date is", outcomes[3])
    print("The total number of Busses leaving Elm Avenue/Rabbit Road heading North is", outcomes[4])
    print("The total number of Vehicles through both junctions not turning left or right is", outcomes[5])
    print(f"The percentage of total vehicles recorded that are trucks for this date is {round((outcomes[1] / outcomes[0]) * 100)}%")
    print("The average number of Bicycles per hour for this date is", outcomes[10])
    print("The total number of Vehicles recorded as over the speed limit for this date is", outcomes[6])
    print("The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is", outcomes[7])
    print("The total number of vehicles recorded through Hanley Highway/Westway Road junction is", outcomes[8])
    print(f"{round((outcomes[9] / outcomes[7]) * 100)}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.")
    print("The highest number of vehicles in an hour on Hanley Highway/Westway is", outcomes[11])
    print(f"The most vehicles through Hanley Highway/Westway were recorded between {outcomes[13]}:00 and {int(outcomes[13]) + 1:02d}:00")
    print("The number of hours of rain for this date is", outcomes[14])


# Task C: Save Results to Text File
def save_results_to_file(outcomes, file):
    """
    Saves the processed outcomes to a text file and appends if the program loops.
    """
    with open("results.txt", "a") as textFile:
        textFile.write("\n\tTRAFFIC DATA ANALYSIS\n")
        textFile.write(f"\nData file selected: {file}")
        textFile.write(f"\nThe total number of vehicles recorded for this date is {outcomes[0]}")
        textFile.write(f"\nThe total number of trucks recorded for this date is {outcomes[1]}")
        textFile.write(f"\nThe total number of electric vehicles for this date is {outcomes[2]}")
        textFile.write(f"\nThe total number of two-wheeled vehicles for this date is {outcomes[3]}")
        textFile.write(f"\nThe total number of Busses leaving Elm Avenue/Rabbit Road heading North is {outcomes[4]}")
        textFile.write(f"\nThe total number of Vehicles through both junctions not turning left or right is {outcomes[5]}")
        textFile.write(f"\nThe percentage of total vehicles recorded that are trucks for this date is {(round((outcomes[1] / outcomes[0]) * 100))}%")
        textFile.write(f"\nThe average number of Bicycles per hour for this date is {round(outcomes[10])}")
        textFile.write(f"\nThe total number of Vehicles recorded as over the speed limit for this date is {outcomes[6]}")
        textFile.write(f"\nThe total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {outcomes[7]}")
        textFile.write(f"\nThe total number of vehicles recorded through Hanley Highway/Westway Road junction is {outcomes[8]}")
        textFile.write(f"\n{round((outcomes[9] / outcomes[7]) * 100)}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.")
        textFile.write(f"\nThe highest number of vehicles in an hour on Hanley Highway/Westway is {outcomes[11]}")
        textFile.write(f"\nThe most vehicles through Hanley Highway/Westway were recorded between {outcomes[13]}:00 and {int(outcomes[13]) + 1:02d}:00")
        textFile.write(f"\nThe number of hours of rain for this date is {outcomes[14]}\n\n")
        textFile.write("\t*************************************************\n\n")
    print("\nSaved to text file successfully as results.txt")


main()


