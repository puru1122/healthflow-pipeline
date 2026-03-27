import pandas as pd
import os

# Create processed folder if not exists
os.makedirs("data/processed", exist_ok=True)

print("Loading raw data...")
df = pd.read_csv("data/raw/hospital_visits.csv")
print(f"Raw data shape: {df.shape}")

# Step 1 - Keep only the useful columns
print("\nSelecting important columns...")
cols = [
    'hospital_pk', 'collection_week', 'state', 'hospital_name',
    'city', 'zip', 'hospital_subtype',
    'total_beds_7_day_avg', 'inpatient_beds_used_7_day_avg',
    'total_icu_beds_7_day_avg', 'icu_beds_used_7_day_avg',
    'inpatient_beds_used_covid_7_day_avg',
    'total_adult_patients_hospitalized_confirmed_covid_7_day_avg',
    'total_pediatric_patients_hospitalized_confirmed_covid_7_day_avg'
]
df = df[cols]
print(f"Columns reduced to: {len(df.columns)}")

# Step 2 - Rename columns to simpler names
print("\nRenaming columns...")
df.columns = [
    'hospital_id', 'week', 'state', 'hospital_name',
    'city', 'zip', 'hospital_type',
    'total_beds', 'inpatient_beds_used',
    'total_icu_beds', 'icu_beds_used',
    'covid_inpatient_beds',
    'adult_covid_patients',
    'pediatric_covid_patients'
]

# Step 3 - Handle missing values
print("\nHandling missing values...")
print(f"Missing values before:\n{df.isnull().sum()}")
df.fillna(0, inplace=True)
print(f"\nMissing values after:\n{df.isnull().sum()}")

# Step 4 - Fix data types
print("\nFixing data types...")
df['week'] = pd.to_datetime(df['week'])
df['zip'] = df['zip'].astype(str)

# Step 5 - Add a bed occupancy rate column
print("\nAdding calculated columns...")
df['bed_occupancy_rate'] = (
    df['inpatient_beds_used'] / df['total_beds'].replace(0, 1) * 100
).round(2).clip(0, 100)

df['icu_occupancy_rate'] = (
    df['icu_beds_used'] / df['total_icu_beds'].replace(0, 1) * 100
).round(2).clip(0, 100)

# Step 6 - Save cleaned data
print("\nSaving cleaned data...")
df.to_csv("data/processed/hospital_clean.csv", index=False)
print(f"Cleaned data saved!")
print(f"Final shape: {df.shape}")
print("\nSample of cleaned data:")
print(df.head())