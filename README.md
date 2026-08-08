# Travel Booking App

Full-stack travel booking system: **React (frontend) → FastAPI (backend) → PostgreSQL (database)**,
containerized with Docker, with a GitHub Actions CI/CD pipeline and ready to deploy to Railway.

```
React (Frontend) → FastAPI (Backend) → PostgreSQL (Database)
       ↓                  ↓
    Docker          Docker Compose
       ↓
    GitHub → GitHub Actions (CI/CD) → Railway (Live URL)
```

## What's included
- JWT-based register / login
- Search flights by origin/destination city
- Search hotels by city
- Book flights (seat availability tracked)
- Book hotels (date range + price calculated per night)
- "My Bookings" page with cancel support
- Pytest test suite for the backend
- Dockerfile for backend + frontend
- docker-compose for local full-stack (Postgres included)
- GitHub Actions CI/CD pipeline (tests → build)
- Sample seed data (5 flights, 5 hotels) so the app is usable immediately

---

## Phase 1 — Install tools (one time, ~15 min)

| Tool | Download | Verify |
|---|---|---|
| Python 3.11 | python.org/downloads — check "Add to PATH" | `python --version` |
| Node.js 20 | nodejs.org (LTS) | `node --version` |
| Git | git-scm.com/download/win | `git --version` |
| Docker Desktop | docs.docker.com/desktop/install/windows-install | `docker --version` |

## Phase 2 — Run the backend (~5 min)

```cmd
cd travel-app\backend
python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
copy .env.example .env
uvicorn main:app --reload
```

Open http://localhost:8000/docs — interactive Swagger UI where you can test every API endpoint.
(Backend defaults to a local SQLite file, `travel.db`, so no database setup is needed for this step.)

## Phase 3 — Run the frontend (~2 min)

Open a second Command Prompt:

```cmd
cd travel-app\frontend
copy .env.example .env
npm install
npm run dev
```

Open http://localhost:3000 — full app is live. Register → search flights → book → check My Bookings.

## Phase 4 — Run everything with Docker (one command)

```cmd
cd travel-app
docker-compose up --build
```

This starts PostgreSQL + FastAPI + React together. Open http://localhost:3000.

## Phase 5 — Push to GitHub

```cmd
cd travel-app
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/travel-booking-app.git
git push -u origin main
```

Go to your repo → **Actions** tab → you'll see the CI pipeline run automatically: backend tests → frontend build → Docker build.

## Phase 6 — Deploy to Railway (~5 min, free)

1. Go to https://railway.app → sign up with GitHub
2. **New Project → Deploy from GitHub** → select your repo
3. Add a **PostgreSQL** database service
4. On the **backend** service, set environment variables:
   - `DATABASE_URL` (copy the connection string from the Railway PostgreSQL service)
   - `SECRET_KEY` (any long random string)
5. Add a second service for the **frontend**, set `VITE_API_URL` to your backend Railway URL + `/api`
6. From now on, every `git push` to `main` → GitHub Actions runs tests → Railway auto-deploys

---

## Project structure

```
travel-app/
├── backend/
│   ├── main.py            # FastAPI app, CORS, startup seeding
│   ├── models.py          # SQLAlchemy models
│   ├── schemas.py         # Pydantic request/response schemas
│   ├── database.py        # DB engine/session
│   ├── auth.py            # Password hashing + JWT
│   ├── routers/
│   │   ├── auth_router.py
│   │   ├── flights.py
│   │   ├── hotels.py
│   │   └── bookings.py
│   ├── tests/test_main.py # Pytest suite
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── pages/ (Login, Register, Flights, Hotels, Bookings)
│   │   ├── components/Navbar.jsx
│   │   ├── api.js
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── Dockerfile
│   └── .env.example
├── docker-compose.yml
├── .github/workflows/ci.yml
└── README.md
```

## Running backend tests

```cmd
cd travel-app\backend
pytest -v
```
