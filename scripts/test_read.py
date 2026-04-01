import pandas as pd

file_path = "data/raw/yellow_tripdata_2024-01.parquet"

df = pd.read_parquet(file_path)

print("Dataset loaded successfully!")
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())