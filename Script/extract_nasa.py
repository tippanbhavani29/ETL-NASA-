# extract_apod.py

import os
import json
import requests
from datetime import date
from dotenv import load_dotenv
from pathlib import Path

# Load API key
load_dotenv()
API_KEY = os.getenv("NASA_API_KEY")

BASE_URL = "https://api.nasa.gov/planetary/apod"

 
BASE_DIR = Path(__file__).resolve().parents[1] / "data"

DATA_DIR = BASE_DIR / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)

IMAGE_DIR = BASE_DIR / "images"
IMAGE_DIR.mkdir(parents=True, exist_ok=True)


 
def download_image(image_url):
    if not image_url:
        print("No image URL found in API response.")
        return None

    filename = image_url.split("/")[-1].split("?")[0]  # clean filename
    save_path = IMAGE_DIR / filename

    try:
        img_data = requests.get(image_url).content
        with open(save_path, "wb") as f:
            f.write(img_data)
        print(f"Image saved to: {save_path}")
        return str(save_path)
    except Exception as e:
        print("Failed to download image:", e)
        return None

 
def extract_apod(date_str):
    params = {
        "api_key": API_KEY,
        "date": date_str,
        "thumbs": True
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        print("Data extracted successfully!")

        raw_file = DATA_DIR / f"apod_{date_str}.json"
        with open(raw_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"Saved raw data to: {raw_file}")

       
        image_url = data.get("hdurl") or data.get("url") or data.get("thumbnail_url")
        download_image(image_url)

        return data

    else:
        print("Error:", response.text)
        return None

 
if __name__ == "__main__":
    today = date.today().isoformat()
    extract_apod("2025-09-02")
