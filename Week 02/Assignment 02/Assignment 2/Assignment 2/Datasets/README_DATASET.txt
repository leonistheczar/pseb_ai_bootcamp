INTRODUCTION TO DATA SCIENCE — URBANRIDE MOCK PRACTICAL EXAM
DATASET NOTES (STUDENT COPY)

These two CSV files are original synthetic teaching data for a fictional bike-share service. They are not real observations, and no Kaggle access or internet connection is needed after download.

FILES
1. bike_trips.csv — 429 rows in the raw file, including accidental exact duplicates.
2. bike_stations.csv — 10 station reference rows.

One bike_trips.csv row records a rental trip (but a few rows repeat earlier records). The fields are:
Trip_ID: rental identifier.
Trip_Date: date (YYYY-MM-DD).
Start_Station_ID: ID of starting station.
Bike_Type: Standard or Electric (or blank).
Rider_Type: Member or Visitor.
Duration_Min: duration in minutes (or blank).
Distance_KM: approximate distance in kilometers.
Base_Fare_PKR: fare in Pakistani rupees before discount (or blank).
Discount_Rate: discount as decimal (0.10 means 10%; or blank).
Payment_Method: Card, Wallet, Cash.
Satisfaction_Rating: feedback 1 to 5 (or blank).

bike_stations.csv fields:
Station_ID: unique station identifier matching Start_Station_ID.
Station_Name: friendly starting-station name.
Zone: city area used for grouped comparisons.
Dock_Capacity: number of bicycle docks at the station.

MOCK EXAM BUSINESS RULES
- Treat a missing discount as 0 (no recorded discount) FOR THIS SYNTHETIC EXAM ONLY.
- Remove rows with no Base_Fare_PKR from revenue analysis; do not invent a fare.
- Keep missing Duration_Min and Satisfaction_Rating as missing (not zero).
- Replace a missing Bike_Type with the label Unknown.
- Net_Fare_PKR = Base_Fare_PKR * (1 - Discount_Rate).
- A trip >= 30 minutes is Long; a trip < 30 minutes is Short; a missing duration is Unknown.

GOOGLE COLAB
Go to https://colab.research.google.com/ and create a notebook. In the left Files panel, upload both CSVs. Then load with pandas.read_csv('bike_trips.csv') and pandas.read_csv('bike_stations.csv').

IMPORTANT: This download contains only dataset files and their descriptions. The instructor solution is in a separate file and should never be shared during a student mock exam.
