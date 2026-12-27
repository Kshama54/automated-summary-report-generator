import csv
from pathlib import Path
from datetime import date, timedelta


BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "clinic_appointments.csv"
OUTPUT_FILE = BASE_DIR / "processed_appointments.csv"


def create_processed_data():

    try:
        if not INPUT_FILE.exists():
            raise FileNotFoundError(
                "clinic_appointments.csv not found."
            )

        required_columns = [
            "appointment_id",
            "booked_on",
            "appointment_date",
            "patient_age"
        ]

        with open(
            INPUT_FILE,
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise ValueError(
                    "Original CSV has no headers."
                )

            missing = [
                col for col in required_columns
                if col not in reader.fieldnames
            ]

            if missing:
                raise ValueError(
                    f"Missing columns: {missing}"
                )

            original_columns = list(reader.fieldnames)
            valid_records = []

            for row in reader:
                try:
                    age = float(row["patient_age"])

                    if not age.is_integer():
                        continue

                    if not 0 <= age <= 120:
                        continue

                    date.fromisoformat(
                        row["booked_on"].strip()
                    )

                    date.fromisoformat(
                        row["appointment_date"].strip()
                    )

                    valid_records.append(row)

                except (ValueError, TypeError, AttributeError):
                    continue

        if len(valid_records) < 30:
            raise ValueError(
                "Not enough valid source records."
            )

        # Select 30 records
        sample_records = valid_records[:30]

        # Add sample-only columns
        for index, record in enumerate(
            sample_records, start=1
        ):
            record["phone_number"] = (
                f"TEST-PHONE-{index:04d}"
            )
            record["error_type"] = ""

        # Deliberate error 1: Missing phone number
        for index in [2, 7, 12]:
            sample_records[index]["phone_number"] = ""
            sample_records[index]["error_type"] = (
                "missing_phone_number"
            )

        # Deliberate error 2: Invalid age
        sample_records[4]["patient_age"] = "150"
        sample_records[4]["error_type"] = "invalid_age"

        sample_records[10]["patient_age"] = "-5"
        sample_records[10]["error_type"] = "invalid_age"

        # Deliberate error 3: Future appointment
        future_date = (
            date.today() + timedelta(days=30)
        ).isoformat()

        for index in [6, 15]:
            sample_records[index]["appointment_date"] = (
                future_date
            )
            sample_records[index]["error_type"] = (
                "future_dated_appointment"
            )

        output_columns = original_columns + [
            "phone_number",
            "error_type"
        ]

        with open(
            OUTPUT_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=output_columns
            )

            writer.writeheader()
            writer.writerows(sample_records)

        print("Processed dataset created successfully!")
        print("Total records:", len(sample_records))
        print("Output file:", OUTPUT_FILE.name)

    except FileNotFoundError as error:
        print("File Error:", error)

    except ValueError as error:
        print("Data Error:", error)

    except PermissionError:
        print("Permission denied while creating CSV.")

    except OSError as error:
        print("File Operation Error:", error)

    except Exception as error:
        print("Unexpected Error:", error)


if __name__ == "__main__":
    create_processed_data()