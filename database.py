# app/database.py

from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# -------------------------------
# 1️⃣ Database Configuration (SQLite)
# -------------------------------
# This creates a local SQLite database file called predictions.db
DATABASE_URL = "sqlite:///./predictions.db"

# Create the database engine
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Create a session maker for interacting with the DB
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for ORM models
Base = declarative_base()


# -------------------------------
# 2️⃣ PredictionResult Table Schema
# -------------------------------
class PredictionResult(Base):
    __tablename__ = "prediction_results"

    id = Column(Integer, primary_key=True, index=True)
    age = Column(Integer)
    salary = Column(Float)
    rating = Column(Integer)
    projects_completed = Column(Integer)
    satisfaction_score = Column(Integer)
    sentiment = Column(Float)
    prediction = Column(String)
    stay_prob = Column(Float)
    leave_prob = Column(Float)


# -------------------------------
# 3️⃣ Create Tables
# -------------------------------
Base.metadata.create_all(bind=engine)
