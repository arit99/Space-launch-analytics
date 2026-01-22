import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATASET_DIR = BASE_DIR / "datasets" / "derived"


def read_csv(file_name: str):
    file_path = DATASET_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(f"{file_name} not found")

    with open(file_path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def get_launches_by_year():
    rows = read_csv("launches_by_year.csv")
    return [
        {
            "year": int(row["LaunchYear"]),
            "count": int(row["launch_count"]),
        }
        for row in rows
    ]


def get_launches_by_country():
    rows = read_csv("launches_by_country.csv")
    return [
        {
            "country": row["SatState"],
            "count": int(row["launch_count"]),
        }
        for row in rows
    ]


def get_success_rate_by_country():
    rows = read_csv("success_rate_by_country.csv")
    return [
        {
            "country": row["SatState"],
            "total_launches": int(row["total_launches"]),
            "successful_launches": int(row["successful_launches"]),
            "success_rate": float(row["success_rate"]),
        }
        for row in rows
    ]
def get_launches_by_vehicle():
    rows = read_csv("launches_by_vehicle.csv")
    return [
        {
            "vehicle": row["LV_Type"],
            "count": int(row["launch_count"]),
        }
        for row in rows
    ]
def get_success_rate_by_year():
    rows = read_csv("success_rate_by_year.csv")
    return [
        {
            "year": int(row["LaunchYear"]),
            "total_launches": int(row["total_launches"]),
            "successful_launches": int(row["successful_launches"]),
            "success_rate": float(row["success_rate"]),
        }
        for row in rows
    ]
def get_launches_by_agency():
    rows = read_csv("launches_by_agency.csv")
    return [
        {
            "agency": row["Agency"],
            "count": int(row["launch_count"]),
        }
        for row in rows
    ]
def get_launches_by_site():
    rows = read_csv("launches_by_site.csv")
    return [
        {
            "site": row["Launch_Site"],
            "count": int(row["launch_count"]),
        }
        for row in rows
    ]
def get_cumulative_launches():
    rows = read_csv("cumulative_launches.csv")
    return [
        {
            "year": int(row["LaunchYear"]),
            "launches": int(row["launch_count"]),
            "cumulative": int(row["cumulative_launches"]),
        }
        for row in rows
    ]
