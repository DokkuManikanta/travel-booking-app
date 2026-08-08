from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


# ---------- Auth ----------
class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str = Field(min_length=6)


class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: str

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# ---------- Flights ----------
class FlightOut(BaseModel):
    id: int
    airline: str
    origin_city: str
    destination_city: str
    departure_time: datetime
    arrival_time: datetime
    price: float
    seats_available: int

    class Config:
        from_attributes = True


# ---------- Hotels ----------
class HotelOut(BaseModel):
    id: int
    name: str
    city: str
    address: str
    price_per_night: float
    rooms_available: int
    rating: float

    class Config:
        from_attributes = True


# ---------- Bookings ----------
class FlightBookingCreate(BaseModel):
    flight_id: int
    passengers: int = Field(default=1, ge=1)


class HotelBookingCreate(BaseModel):
    hotel_id: int
    check_in: datetime
    check_out: datetime
    guests: int = Field(default=1, ge=1)


class BookingOut(BaseModel):
    id: int
    booking_type: str
    flight_id: Optional[int]
    hotel_id: Optional[int]
    check_in: Optional[datetime]
    check_out: Optional[datetime]
    passengers_or_guests: int
    total_price: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
