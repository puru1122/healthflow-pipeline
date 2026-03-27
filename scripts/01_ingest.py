import pandas as pd
import os

# Create folders if they don't exist
os.makedirs("data/raw", exist_ok=True)

print("Loading hospital data...")

df = pd.read_csv("data/raw/hospital_visits.csv")

print("Data loaded successfully!")
print(f"Total rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print("\nColumn names:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())