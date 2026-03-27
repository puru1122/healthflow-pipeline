import pandas as pd
import sqlalchemy as sa

print("Preparing data for Power BI...")
engine = sa.create_engine("sqlite:///database/healthflow.db")

with engine.connect() as conn:
    df = pd.read_sql("SELECT * FROM hospital_data", conn)

# Load predictions
preds = pd.read_csv("data/processed/hospital_predictions.csv")
df['predicted_high_pressure'] = preds['predicted_high_pressure']

# Export 1 - Main dashboard data
df.to_csv("dashboard/main_data.csv", index=False)
print("Main data exported!")

# Export 2 - State summary
state_summary = df.groupby('state').agg(
    total_hospitals=('hospital_id', 'count'),
    avg_bed_occupancy=('bed_occupancy_rate', 'mean'),
    avg_icu_occupancy=('icu_occupancy_rate', 'mean'),
    high_pressure_count=('predicted_high_pressure', 'sum'),
    total_covid_patients=('adult_covid_patients', 'sum')
).round(2).reset_index()
state_summary.to_csv("dashboard/state_summary.csv", index=False)
print("State summary exported!")

# Export 3 - High pressure hospitals
high_pressure = df[df['predicted_high_pressure'] == 1][[
    'hospital_name', 'city', 'state',
    'bed_occupancy_rate', 'icu_occupancy_rate',
    'adult_covid_patients', 'predicted_high_pressure'
]]
high_pressure.to_csv("dashboard/high_pressure_hospitals.csv", index=False)
print("High pressure hospitals exported!")

print(f"\nSummary:")
print(f"Total hospitals: {len(df)}")
print(f"States covered: {df['state'].nunique()}")
print(f"High pressure hospitals: {len(high_pressure)}")
print(f"\n3 files saved in dashboard/ folder!")
print("Ready for Power BI!")