import pandas as pd
import sqlalchemy as sa
import os

# Create database folder
os.makedirs("database", exist_ok=True)

print("Loading cleaned data...")
df = pd.read_csv("data/processed/hospital_clean.csv")
print(f"Rows to load: {len(df)}")

# Create SQLite database
print("\nConnecting to database...")
engine = sa.create_engine("sqlite:///database/healthflow.db")

# Load data into database
print("Loading data into database...")
df.to_sql("hospital_data", engine, if_exists="replace", index=False)
print("Data loaded into database!")

# Verify with some SQL queries
print("\n--- Running SQL queries ---")

with engine.connect() as conn:

    # Query 1 - Total records
    result = pd.read_sql("SELECT COUNT(*) as total_records FROM hospital_data", conn)
    print(f"\nTotal records in database: {result['total_records'][0]}")

    # Query 2 - Records by state
    result = pd.read_sql("""
        SELECT state, COUNT(*) as hospital_count
        FROM hospital_data
        GROUP BY state
        ORDER BY hospital_count DESC
        LIMIT 10
    """, conn)
    print(f"\nTop 10 states by records:\n{result}")

    # Query 3 - Average bed occupancy by state
    result = pd.read_sql("""
        SELECT state,
               ROUND(AVG(bed_occupancy_rate), 2) as avg_bed_occupancy,
               ROUND(AVG(icu_occupancy_rate), 2) as avg_icu_occupancy
        FROM hospital_data
        GROUP BY state
        ORDER BY avg_bed_occupancy DESC
        LIMIT 10
    """, conn)
    print(f"\nTop 10 states by bed occupancy:\n{result}")

print("\nDatabase setup complete!")