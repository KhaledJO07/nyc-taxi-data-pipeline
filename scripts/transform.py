import pandas as pd

# File paths
input_file = "data/raw/yellow_tripdata_2024-01.parquet"
output_file = "data/processed/cleaned_taxi_data.csv"

# Load raw data
print("Loading raw dataset...")
df = pd.read_parquet(input_file)

print(f"Original shape: {df.shape}")

# Keep only useful columns
columns_to_keep = [
    "VendorID",
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime",
    "passenger_count",
    "trip_distance",
    "PULocationID",
    "DOLocationID",
    "payment_type",
    "fare_amount",
    "tip_amount",
    "total_amount"
]

df = df[columns_to_keep]

print(f"Shape after selecting columns: {df.shape}")

# Remove rows with missing important values
df = df.dropna()

print(f"Shape after dropping nulls: {df.shape}")

# Remove invalid rows
df = df[df["trip_distance"] > 0]
df = df[df["fare_amount"] > 0]
df = df[df["total_amount"] > 0]

# Keep only realistic passenger counts
df = df[(df["passenger_count"] >= 1) & (df["passenger_count"] <= 6)]

# Remove rows where dropoff is before pickup
df = df[df["tpep_dropoff_datetime"] > df["tpep_pickup_datetime"]]

# Create trip duration in minutes
df["trip_duration_minutes"] = (
    (df["tpep_dropoff_datetime"] - df["tpep_pickup_datetime"]).dt.total_seconds() / 60
)

# Remove invalid trip durations
df = df[df["trip_duration_minutes"] > 0]

# Create engineered features
df["pickup_date"] = df["tpep_pickup_datetime"].dt.date
df["pickup_hour"] = df["tpep_pickup_datetime"].dt.hour
df["pickup_day_name"] = df["tpep_pickup_datetime"].dt.day_name()

print(f"Final cleaned shape: {df.shape}")

# Save cleaned data
df.to_csv(output_file, index=False)

print(f"Cleaned dataset saved to: {output_file}")
print("Transformation completed successfully!")