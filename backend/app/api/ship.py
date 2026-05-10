"""API router for ship endpoints.

All CRUD operations for ships are defined here.  The router uses the
`ShipService` to perform database interactions.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import SessionLocal
from ..models import ship as ship_schemas
from ..services.ship_service import ShipService

router = APIRouter()

# Dependency to get DB session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Dependency to get service

def get_ship_service(db: Session = Depends(get_db)) -> ShipService:
    return ShipService(db)

@router.post("/", response_model=ship_schemas.Ship, status_code=status.HTTP_201_CREATED)
async def create_ship(ship_in: ship_schemas.ShipCreate, service: ShipService = Depends(get_ship_service)):
    return service.create_ship(ship_in)

@router.get("/{ship_id}", response_model=ship_schemas.Ship)
async def read_ship(ship_id: int, service: ShipService = Depends(get_ship_service)):
    ship = service.get_ship(ship_id)
    if not ship:
        raise HTTPException(status_code=404, detail="Ship not found")
    return ship

@router.get("/", response_model=list[ship_schemas.Ship])
async def list_ships(skip: int = 0, limit: int = 10, service: ShipService = Depends(get_ship_service)):
    return service.list_ships(skip=skip, limit=limit)

@router.put("/{ship_id}", response_model=ship_schemas.Ship)
async def update_ship(ship_id: int, ship_in: ship_schemas.ShipUpdate, service: ShipService = Depends(get_ship_service)):
    ship = service.update_ship(ship_id, ship_in)
    if not ship:
        raise HTTPException(status_code=404, detail="Ship not found")
    return ship

@router.delete("/{ship_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_ship(ship_id: int, service: ShipService = Depends(get_ship_service)):
    success = service.delete_ship(ship_id)
    if not success:
        raise HTTPException(status_code=404, detail="Ship not found")
    return None
