"""FastAPI application entry point for the port management backend.

This module sets up the FastAPI app, includes routers, and configures the database
session dependency.  It is intentionally lightweight so that it can be used in
Docker, local development, or as a library.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api.ship import router as ship_router
from .database import SessionLocal, engine
from .models import Base

# Create all tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Port Management API",
    description="API for managing ship schedules and port operations.",
    version="0.1.0",
)

# Allow CORS for local dev; adjust origins in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(ship_router, prefix="/ships", tags=["ships"])

# Dependency to get DB session
@app.middleware("http")
async def db_session_middleware(request, call_next):
    response = None
    try:
        request.state.db = SessionLocal()
        response = await call_next(request)
    finally:
        request.state.db.close()
    return response

# Simple health check
@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok"}
