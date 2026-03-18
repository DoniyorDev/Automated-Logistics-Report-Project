import csv

drivers = {}
with open("trips.txt") as file:
    for line in file:
        line = line.replace("Driver: ", "").replace("Miles: ", "").replace("Fuel: ", "").strip().split(", ")
        line[1] = float(line[1])
        line[2] = float(line[2])
        name = line[0]
        miles = line[1]
        fuel = line[2]

        if name not in drivers:
            drivers[name] = {"miles": miles, "fuel": fuel}

        else:
            drivers[name]["miles"] += miles
            drivers[name]["fuel"] += fuel

for driver in drivers:
    drivers[driver]["mpg"] = round(drivers[driver]["miles"] / drivers[driver]["fuel"] ,2)

report_list = []

for name, stats in drivers.items():
    row = [name, stats['miles'], stats['fuel'], stats['mpg']]
    report_list.append(row)

leaderboard = sorted(report_list, key=lambda x: x[3], reverse=True)

with open("driver_stats.csv", "w", newline="") as file:
    file = csv.writer(file)
    file.writerow(["Name", "Miles", "Fuel", "MPG"])
    file.writerows(leaderboard)