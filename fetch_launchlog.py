import requests
from datetime import datetime
import os

URL = "https://planet4589.org/space/gcat/tsv/derived/launchlog.tsv"

def fetch_launchlog():
    print("Downloading launch log...")

    response = requests.get(
    URL,
    timeout=30,
    headers={
        "Cache-Control": "no-cache",
        "Pragma": "no-cache",
        "User-Agent": "SpaceLaunchAnalytics/1.0"
    }
)

    response.raise_for_status()

    os.makedirs("datasets/raw", exist_ok=True)

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M")
    file_path = f"datasets/raw/launchlog_{timestamp}.tsv"

    with open(file_path, "wb") as f:
        f.write(response.content)

    print(f"Saved file to: {file_path}")

fetch_launchlog()
