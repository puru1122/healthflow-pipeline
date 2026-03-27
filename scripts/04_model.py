import pandas as pd
import sqlalchemy as sa
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import os

print("Loading data from database...")
engine = sa.create_engine("sqlite:///database/healthflow.db")

with engine.connect() as conn:
    df = pd.read_sql("SELECT * FROM hospital_data", conn)

print(f"Rows loaded: {len(df)}")

# Step 1 - Create target variable
# If ICU occupancy is above 80% we flag it as HIGH PRESSURE
print("\nCreating target variable...")
df['icu_high_pressure'] = (df['icu_occupancy_rate'] >= 80).astype(int)
print(f"High pressure cases: {df['icu_high_pressure'].sum()}")
print(f"Normal cases: {(df['icu_high_pressure'] == 0).sum()}")

# Step 2 - Select features
print("\nSelecting features...")
features = [
    'total_beds', 'inpatient_beds_used',
    'total_icu_beds', 'icu_beds_used',
    'covid_inpatient_beds', 'adult_covid_patients',
    'pediatric_covid_patients', 'bed_occupancy_rate'
]
X = df[features]
y = df['icu_high_pressure']

# Step 3 - Split data
print("\nSplitting data into train and test...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"Training rows: {len(X_train)}")
print(f"Testing rows: {len(X_test)}")

# Step 4 - Train the model
print("\nTraining Random Forest model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("Model trained!")

# Step 5 - Evaluate the model
print("\nEvaluating model...")
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {round(accuracy * 100, 2)}%")
print("\nDetailed Report:")
print(classification_report(y_test, y_pred))

# Step 6 - Feature importance
print("\nFeature Importance (what matters most):")
importance = pd.DataFrame({
    'feature': features,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)
print(importance)

# Step 7 - Save predictions back to CSV
print("\nSaving predictions...")
df['predicted_high_pressure'] = model.predict(X)
df.to_csv("data/processed/hospital_predictions.csv", index=False)
print("Predictions saved!")

print("\nML Model complete!")