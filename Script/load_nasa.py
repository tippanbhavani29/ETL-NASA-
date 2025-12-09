import os
import pandas as pd
from supabase import create_client
from dotenv import load_dotenv

def load_apod():
    # Load environment variables
    load_dotenv()

    url = os.getenv("supabase_url")
    key = os.getenv("supabase_key")

    if not url or not key:
        raise ValueError("Missing SUPABASE credentials. Check .env file.")

    supabase = create_client(url, key)

    staged_path = "../data/staged/apod_metadata1.csv"

    if not os.path.exists(staged_path):
        raise FileNotFoundError(f"Staged file not found: {staged_path}")

    # Read staged CSV
    df = pd.read_csv(staged_path)

    # Convert df → list of dicts for supabase insertion
    records = df.to_dict(orient="records")

    # UPSERT so duplicates don’t occur (date is unique)
    response = supabase.table("nasa_apod").upsert(records).execute()

    print("Load completed!")
    print("Inserted rows:", len(records))
     

    return response


if __name__ == "__main__":
    load_apod()
