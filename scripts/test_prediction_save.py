import sys
from pathlib import Path
# ensure repo root is on sys.path so "import predictor..." works
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import os
import json
import sqlite3
from predictor.ml_model import predictor

# Train if needed
if not predictor.is_trained:
    print("Training model (this may take a while)...")
    predictor.train_model(compare_models=False)

# Example input — adapt keys if your preprocess expects different names
sample = {
    "longitude": -122.23,
    "latitude": 37.88,
    "housing_median_age": 41,
    "total_rooms": 880,
    "total_bedrooms": 129,
    "population": 322,
    "households": 126,
    "median_income": 8.3252,
    "ocean_proximity": "NEAR BAY",
}

price = predictor.predict_price(sample)
print("Predicted price:", price)

# Show saved records
db_path = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "predictor", "predictions.db"))
print("DB path:", db_path)

conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("SELECT id, model_name, input_data, predicted_price, created_at FROM predictions ORDER BY id DESC LIMIT 10")
for row in cur.fetchall():
    try:
        inp = json.loads(row[2])
    except Exception:
        inp = row[2]
    print(row[0], row[1], inp, row[3], row[4])
conn.close()