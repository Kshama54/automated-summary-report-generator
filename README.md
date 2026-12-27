# Automated Summary Report Generator

## Project ID
PD-184-W1-03

## Project Overview
This project automates the generation of summary reports
from clinic appointment data using Python.

It reads processed appointment records, calculates valid
and rejected entries, categorizes validation errors, and
generates a daily summary report.

## Dataset
Original dataset: clinic_appointments.csv

The original dataset contains 3,825 records and 17 columns.

A processed sample dataset containing 30 records is
created to test the summary generator.

## Project Files

- clinic_appointments.csv
  Original clinic appointment dataset.

- create_processed_data.py
  Creates the processed sample dataset with deliberate
  validation errors.

- processed_appointments.csv
  Contains 30 processed appointment records and error tags.

- summary_generator.py
  Calculates summary statistics and generates the report.

- daily_summary_report.txt
  Automatically generated summary report.

## Technologies Used

- Python
- CSV File Handling
- Dictionary Manipulation
- Data Aggregation
- Counter
- Exception Handling

## Validation Error Categories

1. Missing phone number
2. Invalid age
3. Future-dated appointment

## How to Run

Step 1:
python create_processed_data.py

Step 2:
python summary_generator.py

## Expected Summary

Total appointments: 30
Valid entries: 23
Rejected entries: 7
Success rate: 76.67%

## Output

The program generates daily_summary_report.txt
in the project root directory.

## Error Handling

The project uses try-except blocks to handle:
- Missing files
- Invalid data
- Permission errors
- File operation errors
- Unexpected errors

## Skills Practised

- Python File I/O
- Data Aggregation
- Dictionary Manipulation
- Error Handling
-