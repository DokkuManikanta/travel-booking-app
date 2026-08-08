from datetime import datetime, timedelta

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import models
from database import engine, SessionLocal, Base
from routers import auth_router, flights, hotels, bookings

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Travel Booking API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router)
app.include_router(flights.router)
app.include_router(hotels.router)
app.include_router(bookings.router)


def seed_data():
    db = SessionLocal()
    try:
        if db.query(models.Flight).count() == 0:
            base = datetime.utcnow() + timedelta(days=3)
            flights_data = [
                ("IndiGo", "Bengaluru", "Delhi", base, base + timedelta(hours=2, minutes=40), 4500.0, 40),
                ("Air India", "Bengaluru", "Mumbai", base + timedelta(hours=5), base + timedelta(hours=6, minutes=45), 5200.0, 30),
                ("Vistara", "Delhi", "Goa", base + timedelta(days=1), base + timedelta(days=1, hours=2, minutes=30), 6100.0, 25),
                ("SpiceJet", "Mumbai", "Bengaluru", base + timedelta(days=1, hours=3), base + timedelta(days=1, hours=4, minutes=50), 3900.0, 45),
                ("IndiGo", "Bengaluru", "Goa", base + timedelta(days=2), base + timedelta(days=2, hours=1, minutes=20), 3200.0, 50),
            ]
            for airline, origin, dest, dep, arr, price, seats in flights_data:
                db.add(models.Flight(
                    airline=airline, origin_city=origin, destination_city=dest,
                    departure_time=dep, arrival_time=arr, price=price, seats_available=seats,
                ))

        if db.query(models.Hotel).count() == 0:
            hotels_data = [
                ("Taj Palace", "Delhi", "1 Diplomatic Enclave, New Delhi", 8500.0, 15, 4.7),
                ("The Leela", "Bengaluru", "23 Airport Road, Bengaluru", 7200.0, 20, 4.6),
                ("Grand Hyatt", "Mumbai", "Bandra Kurla Complex, Mumbai", 9100.0, 18, 4.5),
                ("Goa Marriott Resort", "Goa", "Miramar Beach, Panaji", 6800.0, 25, 4.4),
                ("ITC Gardenia", "Bengaluru", "Residency Road, Bengaluru", 6500.0, 22, 4.5),
            ]
            for name, city, address, price, rooms, rating in hotels_data:
                db.add(models.Hotel(
                    name=name, city=city, address=address,
                    price_per_night=price, rooms_available=rooms, rating=rating,
                ))
        db.commit()
    finally:
        db.close()


@app.on_event("startup")
def on_startup():
    seed_data()


@app.get("/api/health")
def health_check():
    return {"status": "ok"}


@app.get("/")
def root():
    return {"message": "Travel Booking API is running. Visit /docs for the interactive API docs."}
