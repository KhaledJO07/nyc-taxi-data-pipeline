import pandas as pd
from sqlalchemy import create_engine

# File path
file_path = "data/processed/cleaned_taxi_data.csv"

# PostgreSQL TCP connection
engine = create_engine("postgresql+psycopg2://postgres:1234@127.0.0.1:5433/nyc_taxi_db")

print("Loading cleaned CSV...")
df = pd.read_csv(file_path)

# Rename columns to match SQL table
df = df.rename(columns={
    "VendorID": "vendor_id",
    "tpep_pickup_datetime": "pickup_datetime",
    "tpep_dropoff_datetime": "dropoff_datetime",
    "PULocationID": "pickup_location_id",
    "DOLocationID": "dropoff_location_id"
})

print(f"Rows to load: {len(df)}")

# Load into PostgreSQL
df.to_sql("taxi_trips", engine, if_exists="append", index=False)

print("Data loaded successfully into PostgreSQL!")