import pandas as pd
from pathlib import Path

RAW_DIR = Path("datasets/raw")
DERIVED_DIR = Path("datasets/derived")


def get_latest_launchlog() -> Path:
    files = sorted(RAW_DIR.glob("launchlog_*.tsv"))
    if not files:
        raise FileNotFoundError("No launchlog TSV files found.")
    return files[-1]


def load_launchlog(path: Path) -> pd.DataFrame:
    """
    Load GCAT launch log TSV with correct headers.
    """
    with open(path, "r", encoding="utf-8") as f:
        header_line = None
        for line in f:
            if line.startswith("#Launch_Tag"):
                header_line = line.lstrip("#").strip()
                break

    if header_line is None:
        raise ValueError("Could not find header line in launchlog TSV.")

    columns = header_line.split("\t")

    df = pd.read_csv(
        path,
        sep="\t",
        comment="#",
        names=columns,
        dtype=str,
        low_memory=False
    )

    return df



def generate_by_year(df: pd.DataFrame):
    df["LaunchYear"] = df["Launch_Date"].str.slice(0, 4)

    by_year = (
        df.dropna(subset=["LaunchYear"])
          .groupby("LaunchYear")
          .size()
          .reset_index(name="launch_count")
          .sort_values("LaunchYear")
    )

    by_year.to_csv(DERIVED_DIR / "launches_by_year.csv", index=False)


def generate_by_country(df: pd.DataFrame):
    by_country = (
        df.dropna(subset=["SatState"])
          .groupby("SatState")
          .size()
          .reset_index(name="launch_count")
          .sort_values("launch_count", ascending=False)
    )

    by_country.to_csv(DERIVED_DIR / "launches_by_country.csv", index=False)
def generate_success_by_country(df: pd.DataFrame):
    filtered = df.dropna(subset=["SatState", "Launch_Code"])

    summary = (
        filtered.assign(
            is_success=filtered["Launch_Code"].eq("OS")
        )
        .groupby("SatState")
        .agg(
            total_launches=("Launch_Code", "count"),
            successful_launches=("is_success", "sum"),
        )
        .reset_index()
    )

    summary["success_rate"] = (
        summary["successful_launches"] / summary["total_launches"]
    )

    summary = summary.sort_values("total_launches", ascending=False)

    summary.to_csv(
        DERIVED_DIR / "success_rate_by_country.csv",
        index=False
    )

def generate_by_vehicle(df: pd.DataFrame):
    by_vehicle = (
        df.dropna(subset=["LV_Type"])
          .groupby("LV_Type")
          .size()
          .reset_index(name="launch_count")
          .sort_values("launch_count", ascending=False)
    )

    by_vehicle.to_csv(
        DERIVED_DIR / "launches_by_vehicle.csv",
        index=False
    )
def generate_success_by_year(df: pd.DataFrame):
    df = df.dropna(subset=["Launch_Date", "Launch_Code"])
    df["LaunchYear"] = df["Launch_Date"].str.slice(0, 4)

    summary = (
        df.assign(is_success=df["Launch_Code"].eq("OS"))
          .groupby("LaunchYear")
          .agg(
              total_launches=("Launch_Code", "count"),
              successful_launches=("is_success", "sum"),
          )
          .reset_index()
          .sort_values("LaunchYear")
    )

    summary["success_rate"] = (
        summary["successful_launches"] / summary["total_launches"]
    )

    summary.to_csv(
        DERIVED_DIR / "success_rate_by_year.csv",
        index=False
    )
def generate_by_agency(df: pd.DataFrame):
    by_agency = (
        df.dropna(subset=["Agency"])
          .groupby("Agency")
          .size()
          .reset_index(name="launch_count")
          .sort_values("launch_count", ascending=False)
    )

    by_agency.to_csv(
        DERIVED_DIR / "launches_by_agency.csv",
        index=False
    )
def generate_by_launch_site(df: pd.DataFrame):
    by_site = (
        df.dropna(subset=["Launch_Site"])
          .groupby("Launch_Site")
          .size()
          .reset_index(name="launch_count")
          .sort_values("launch_count", ascending=False)
    )

    by_site.to_csv(
        DERIVED_DIR / "launches_by_site.csv",
        index=False
    )
def generate_cumulative_launches(df: pd.DataFrame):
    df = df.dropna(subset=["Launch_Date"])
    df["LaunchYear"] = df["Launch_Date"].str.slice(0, 4)

    by_year = (
        df.groupby("LaunchYear")
          .size()
          .reset_index(name="launch_count")
          .sort_values("LaunchYear")
    )

    by_year["cumulative_launches"] = by_year["launch_count"].cumsum()

    by_year.to_csv(
        DERIVED_DIR / "cumulative_launches.csv",
        index=False
    )

def main():
    DERIVED_DIR.mkdir(parents=True, exist_ok=True)

    launchlog = get_latest_launchlog()
    print(f"[INFO] Using source file: {launchlog.name}")

    df = load_launchlog(launchlog)

    generate_by_year(df)
    generate_by_country(df)
    generate_success_by_country(df)
    generate_by_vehicle(df)
    generate_success_by_year(df)
    generate_by_agency(df)
    generate_by_launch_site(df)
    generate_cumulative_launches(df)

    print("[INFO] Derived CSVs generated successfully.")



main()
