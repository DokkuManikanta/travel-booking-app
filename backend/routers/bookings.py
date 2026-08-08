from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db
from auth import get_current_user

router = APIRouter(prefix="/api/bookings", tags=["bookings"])


@router.post("/flights", response_model=schemas.BookingOut, status_code=201)
def book_flight(
    payload: schemas.FlightBookingCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    flight = db.query(models.Flight).filter(models.Flight.id == payload.flight_id).first()
    if not flight:
        raise HTTPException(status_code=404, detail="Flight not found")
    if flight.seats_available < payload.passengers:
        raise HTTPException(status_code=400, detail="Not enough seats available")

    flight.seats_available -= payload.passengers
    booking = models.Booking(
        user_id=current_user.id,
        booking_type="flight",
        flight_id=flight.id,
        passengers_or_guests=payload.passengers,
        total_price=flight.price * payload.passengers,
        status="confirmed",
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


@router.post("/hotels", response_model=schemas.BookingOut, status_code=201)
def book_hotel(
    payload: schemas.HotelBookingCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    hotel = db.query(models.Hotel).filter(models.Hotel.id == payload.hotel_id).first()
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")
    if payload.check_out <= payload.check_in:
        raise HTTPException(status_code=400, detail="check_out must be after check_in")
    if hotel.rooms_available < 1:
        raise HTTPException(status_code=400, detail="No rooms available")

    nights = (payload.check_out - payload.check_in).days
    hotel.rooms_available -= 1
    booking = models.Booking(
        user_id=current_user.id,
        booking_type="hotel",
        hotel_id=hotel.id,
        check_in=payload.check_in,
        check_out=payload.check_out,
        passengers_or_guests=payload.guests,
        total_price=hotel.price_per_night * max(nights, 1),
        status="confirmed",
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


@router.get("/me", response_model=list[schemas.BookingOut])
def my_bookings(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    return (
        db.query(models.Booking)
        .filter(models.Booking.user_id == current_user.id)
        .order_by(models.Booking.created_at.desc())
        .all()
    )


@router.post("/{booking_id}/cancel", response_model=schemas.BookingOut)
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    booking = (
        db.query(models.Booking)
        .filter(models.Booking.id == booking_id, models.Booking.user_id == current_user.id)
        .first()
    )
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    if booking.status == "cancelled":
        raise HTTPException(status_code=400, detail="Booking already cancelled")

    booking.status = "cancelled"
    if booking.booking_type == "flight" and booking.flight_id:
        flight = db.query(models.Flight).filter(models.Flight.id == booking.flight_id).first()
        if flight:
            flight.seats_available += booking.passengers_or_guests
    elif booking.booking_type == "hotel" and booking.hotel_id:
        hotel = db.query(models.Hotel).filter(models.Hotel.id == booking.hotel_id).first()
        if hotel:
            hotel.rooms_available += 1

    db.commit()
    db.refresh(booking)
    return booking
