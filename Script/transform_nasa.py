import pandas as pd
import glob 
import os
import json
from datetime import datetime, timezone   # <-- FIXED

def transform_apod():
    os.makedirs("../data/staged", exist_ok=True)
    files = sorted(glob.glob("../data/raw/apod_*.json"))
    if not files:
        raise FileNotFoundError("No apod JSON files found in ../data/raw")

    latest_file = files[-1]
    with open(latest_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame({
        "date": [data["date"]],
        "title": [data["title"]],
        "explanation": [data["explanation"]],
        "media_type": [data["media_type"]],
        "image_url": [data.get("hdurl") or data["url"]],
        "inserted_at": [datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")]  # <-- FIXED
    })

    out_path = "../data/staged/apod_metadata1.csv"

    try:
        df["date"] = pd.to_datetime(df["date"]).dt.date
    except Exception:
        pass

    df.to_csv(out_path, index=False, encoding="utf-8")
    print(f"Transformed {len(df)} record(s) from {os.path.basename(latest_file)} -> {out_path}")

    return df

if __name__ == "__main__":
    df = transform_apod()
   