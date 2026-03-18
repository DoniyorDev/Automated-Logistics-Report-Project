# Logistics Data Automation Tool 🚛

### Project Overview
This Python script automates the processing of raw, unstructured trip logs for a logistics company. It cleans "messy" text data, aggregates totals for individual drivers, and calculates fuel efficiency (MPG).

### Features
- **Data Cleaning:** Removes boilerplate text from raw logs using Python string manipulation.
- **Data Aggregation:** Uses nested dictionaries to sum miles and fuel for drivers with multiple entries.
- **Efficiency Logic:** Calculates total Miles Per Gallon (MPG) for a sorted leaderboard.
- **Professional Export:** Generates a clean, sorted `.csv` report ready for Excel.

### How to Use
1. Place your trip data in `trips.txt` following the format: `Driver: Name, Miles: 100, Fuel: 10`.
2. Run `python report_generator.py`.
3. Open `driver_stats.csv` to see the results.

### Technologies Used
- Python 3.x
- CSV Module