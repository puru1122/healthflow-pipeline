# HealthFlow — Hospital ICU Pressure Intelligence Pipeline

An end-to-end healthcare data pipeline that ingests real hospital data, 
cleans it, stores it in SQL, predicts ICU pressure using Machine Learning, 
and delivers insights via a Power BI dashboard.

## Project Overview
Hospitals struggle to predict ICU bed pressure in advance. This pipeline 
automates the full data journey — from raw CMS data to actionable insights.

## Tech Stack
- **Python** — data ingestion, cleaning, ML model
- **Pandas** — data cleaning and transformation  
- **SQL / SQLite** — structured data storage
- **Scikit-learn** — Random Forest ML model (87% accuracy)
- **Power BI** — interactive dashboard

## Dataset
Real hospital data from CMS (Centers for Medicare & Medicaid Services)
- 1,000 hospital records
- 14 US states
- ICU beds, bed occupancy, COVID patients, influenza data

## Pipeline Steps
1. `01_ingest.py` — Load raw CMS hospital dataset
2. `02_clean.py` — Clean, handle nulls, engineer features
3. `03_load_db.py` — Store clean data in SQLite database
4. `04_model.py` — Train Random Forest to predict ICU pressure
5. `05_export.py` — Export results for Power BI dashboard

## ML Model Results
- Algorithm: Random Forest Classifier
- Accuracy: 87%
- Target: Predict if a hospital will face high ICU pressure (>80% occupancy)
- Top feature: ICU beds used

## Dashboard Insights
- Map of high pressure hospitals by state
- Bed occupancy rates by state
- High pressure hospital list
- ICU vs bed occupancy scatter plot

## How to Run
```bash
pip install pandas numpy scikit-learn sqlalchemy openpyxl
python scripts/01_ingest.py
python scripts/02_clean.py
python scripts/03_load_db.py
python scripts/04_model.py
python scripts/05_export.py
```

## Author
Puru Singh | Data Analyst
