import csv
from pathlib import Path
from collections import Counter
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "processed_appointments.csv"
OUTPUT_FILE = BASE_DIR / "daily_summary_report.txt"


def generate_summary():

    try:
        # Read processed appointment data
        with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:

            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise ValueError("CSV file has no headers.")

            if "error_type" not in reader.fieldnames:
                raise ValueError("error_type column is missing.")

            records = list(reader)

        if not records:
            raise ValueError("CSV file contains no records.")

        # Initialize counters
        total_appointments = len(records)
        valid_entries = 0
        rejected_entries = 0

        error_counts = Counter()

        # Analyze each appointment
        for record in records:

            error = (record.get("error_type") or "").strip()

            if error == "":
                valid_entries += 1

            else:
                rejected_entries += 1

                error_counts[error] += 1

        # Calculate success rate
        success_rate = (
            valid_entries / total_appointments
        ) * 100

        # Create report
        report = []

        report.append("=" * 50)
        report.append("CLINIC APPOINTMENT SUMMARY REPORT")
        report.append("=" * 50)

        report.append(
            "Report Generated: "
            + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

        report.append("-" * 50)

        report.append(
            f"Total Appointments Processed : {total_appointments}"
        )

        report.append(
            f"Valid Entries                : {valid_entries}"
        )

        report.append(
            f"Rejected Entries             : {rejected_entries}"
        )

        report.append(
            f"Success Rate                 : {success_rate:.2f}%"
        )

        report.append("-" * 50)
        report.append("REJECTION BREAKDOWN")
        report.append("-" * 50)

        if error_counts:

            for error_type, count in sorted(error_counts.items()):

                report.append(
                    f"{error_type.replace('_', ' ').title()} : {count}"
                )

        else:
            report.append("No validation errors found.")

        report.append("-" * 50)
        report.append("END OF REPORT")
        report.append("=" * 50)

        report_text = "\n".join(report)

        # Save report to text file
        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            file.write(report_text)

        print(report_text)

        print("\nReport saved successfully!")
        print("Output file:", OUTPUT_FILE.name)

    except FileNotFoundError as error:
        print("File Error:", error)

    except ValueError as error:
        print("Data Error:", error)

    except PermissionError:
        print("Permission denied. Check file access.")

    except OSError as error:
        print("File operation error:", error)

    except Exception as error:
        print("Unexpected Error:", error)


if __name__ == "__main__":
    generate_summary()