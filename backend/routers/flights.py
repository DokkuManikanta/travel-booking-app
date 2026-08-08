from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db

router = APIRouter(prefix="/api/flights", tags=["flights"])


@router.get("", response_model=list[schemas.FlightOut])
def search_flights(
    origin_city: Optional[str] = Query(default=None),
    destination_city: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(models.Flight)
    if origin_city:
        query = query.filter(models.Flight.origin_city.ilike(f"%{origin_city}%"))
    if destination_city:
        query = query.filter(models.Flight.destination_city.ilike(f"%{destination_city}%"))
    return query.order_by(models.Flight.departure_time).all()


@router.get("/{flight_id}", response_model=schemas.FlightOut)
def get_flight(flight_id: int, db: Session = Depends(get_db)):
    flight = db.query(models.Flight).filter(models.Flight.id == flight_id).first()
    if not flight:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Flight not found")
    return flight
