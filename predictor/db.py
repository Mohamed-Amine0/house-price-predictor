from datetime import datetime
import json
import os
from sqlalchemy import create_engine, Column, Integer, Float, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, "predictions.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class Prediction(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String(128), nullable=False)
    input_data = Column(Text, nullable=False)  # JSON string
    predicted_price = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

def init_db():
    """Create DB file and tables if they don't exist."""
    Base.metadata.create_all(bind=engine)

def save_prediction(input_dict, model_name, predicted_price):
    """Persist a prediction record and return its id."""
    session = SessionLocal()
    try:
        record = Prediction(
            model_name=model_name or "best_model",
            input_data=json.dumps(input_dict),
            predicted_price=float(predicted_price)
        )
        session.add(record)
        session.commit()
        session.refresh(record)
        return record.id
    finally:
        session.close()