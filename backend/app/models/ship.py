"""Pydantic models for request/response schemas.

These models are used by the API layer and are independent of the database
implementation.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

class ShipBase(BaseModel):
    name: str = Field(..., example="Evergreen")
    arrival_time: datetime = Field(..., example="2024-10-01T08:00:00Z")
    departure_time: datetime = Field(..., example="2024-10-05T18:00:00Z")
    cargo_type: str = Field(..., example="containers")
    cargo_weight: float = Field(..., example=12000.5)

class ShipCreate(ShipBase):
    pass

class ShipUpdate(BaseModel):
    name: Optional[str] = None
    arrival_time: Optional[datetime] = None
    departure_time: Optional[datetime] = None
    cargo_type: Optional[str] = None
    cargo_weight: Optional[float] = None

class ShipInDBBase(ShipBase):
    id: int

    class Config:
        orm_mode = True

class Ship(ShipInDBBase):
    pass

class ShipList(BaseModel):
    ships: list[Ship]
    total: int
    page: int
    size: int
