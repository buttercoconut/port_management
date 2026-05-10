"""Service layer for ship operations.

The service encapsulates business logic and interacts with the database via
SQLAlchemy sessions.  It is intentionally simple but can be expanded with
validation, caching, or external integrations.
"""

from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import Session

from ..models import ship as ship_models
from ..models.ship import ShipCreate, ShipUpdate, Ship as ShipSchema
from ..database import Ship as ShipDB

class ShipService:
    def __init__(self, db: Session):
        self.db = db

    def create_ship(self, ship_in: ShipCreate) -> ShipSchema:
        ship_db = ShipDB(**ship_in.dict())
        self.db.add(ship_db)
        self.db.commit()
        self.db.refresh(ship_db)
        return ShipSchema.from_orm(ship_db)

    def get_ship(self, ship_id: int) -> Optional[ShipSchema]:
        ship_db = self.db.query(ShipDB).filter(ShipDB.id == ship_id).first()
        return ShipSchema.from_orm(ship_db) if ship_db else None

    def list_ships(self, skip: int = 0, limit: int = 10) -> List[ShipSchema]:
        ships = self.db.query(ShipDB).offset(skip).limit(limit).all()
        return [ShipSchema.from_orm(s) for s in ships]

    def update_ship(self, ship_id: int, ship_in: ShipUpdate) -> Optional[ShipSchema]:
        ship_db = self.db.query(ShipDB).filter(ShipDB.id == ship_id).first()
        if not ship_db:
            return None
        for field, value in ship_in.dict(exclude_unset=True).items():
            setattr(ship_db, field, value)
        self.db.commit()
        self.db.refresh(ship_db)
        return ShipSchema.from_orm(ship_db)

    def delete_ship(self, ship_id: int) -> bool:
        ship_db = self.db.query(ShipDB).filter(ShipDB.id == ship_id).first()
        if not ship_db:
            return False
        self.db.delete(ship_db)
        self.db.commit()
        return True
