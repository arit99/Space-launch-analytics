import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PYTHON_EXEC = sys.executable


def run_script(script_name: str):
    script_path = BASE_DIR / script_name
    print(f"[INFO] Running {script_name}")

    subprocess.run(
        [PYTHON_EXEC, str(script_path)],
        check=True
    )

def cleanup_old_launchlogs(keep_latest: int = 1):
    raw_dir = BASE_DIR / "datasets" / "raw"
    files = sorted(raw_dir.glob("launchlog_*.tsv"))

    if len(files) <= keep_latest:
        return

    old_files = files[:-keep_latest]

    for file in old_files:
        print(f"[INFO] Deleting old launchlog: {file.name}")
        file.unlink()
def cleanup_derived_data():
    derived_dir = BASE_DIR / "datasets" / "derived"

    if not derived_dir.exists():
        return

    for file in derived_dir.glob("*.csv"):
        print(f"[INFO] Deleting derived file: {file.name}")
        file.unlink()
def main():
    run_script("fetch_launchlog.py")
    cleanup_old_launchlogs(keep_latest=1)
    cleanup_derived_data()
    run_script("generate_derived.py")
    print("[INFO] Pipeline completed successfully")




if __name__ == "__main__":
    main()