"""SQLAlchemy ORM model for ships.

The table stores basic information about a ship's schedule and cargo.
"""

from datetime import datetime

from sqlalchemy import Column, Float, Integer, String, DateTime
from ..database import Base

class Ship(Base):
    __tablename__ = "ships"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    arrival_time = Column(DateTime, nullable=False)
    departure_time = Column(DateTime, nullable=False)
    cargo_type = Column(String, nullable=False)
    cargo_weight = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
