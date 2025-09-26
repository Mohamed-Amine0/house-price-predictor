from pathlib import Path
import sys
# ensure repo root is on sys.path so "import predictor..." works
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import json
from predictor.db import SessionLocal, Prediction

session = SessionLocal()
try:
    rows = session.query(Prediction).order_by(Prediction.id.desc()).all()
    for r in rows:
        try:
            inp = json.loads(r.input_data)
        except Exception:
            inp = r.input_data
        print(f"id={r.id} model={r.model_name} price={r.predicted_price} at={r.created_at}")
        print(" input:", inp)
        print("-" * 60)
finally:
    session.close()