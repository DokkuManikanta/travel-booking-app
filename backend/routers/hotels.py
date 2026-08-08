from typing import Optional
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db

router = APIRouter(prefix="/api/hotels", tags=["hotels"])


@router.get("", response_model=list[schemas.HotelOut])
def search_hotels(
    city: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(models.Hotel)
    if city:
        query = query.filter(models.Hotel.city.ilike(f"%{city}%"))
    return query.order_by(models.Hotel.name).all()


@router.get("/{hotel_id}", response_model=schemas.HotelOut)
def get_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    return hotel
