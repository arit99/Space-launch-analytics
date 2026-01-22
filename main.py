from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.analytics import (
    get_launches_by_year,
    get_launches_by_country,
    get_success_rate_by_country,
    get_launches_by_vehicle,
    get_success_rate_by_year,
    get_launches_by_agency,
    get_launches_by_site,
    get_cumulative_launches,
)

app = FastAPI(title="Space Launch Analytics API")

# --- CORS ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Health check ---
@app.get("/api/health")
def health_check():
    return {"status": "ok"}


# --- Existing ---
@app.get("/api/launches-per-year")
def launches_per_year():
    return get_launches_by_year()


@app.get("/api/launches-by-country")
def launches_by_country():
    return get_launches_by_country()


@app.get("/api/success-rate-by-country")
def success_rate_by_country():
    return get_success_rate_by_country()


# --- NEW: Vehicles ---
@app.get("/api/launches-by-vehicle")
def launches_by_vehicle():
    return get_launches_by_vehicle()


# --- NEW: Time / Reliability ---
@app.get("/api/success-rate-by-year")
def success_rate_by_year():
    return get_success_rate_by_year()


@app.get("/api/cumulative-launches")
def cumulative_launches():
    return get_cumulative_launches()


# --- NEW: Organizations ---
@app.get("/api/launches-by-agency")
def launches_by_agency():
    return get_launches_by_agency()


# --- NEW: Infrastructure ---
@app.get("/api/launches-by-site")
def launches_by_site():
    return get_launches_by_site()
