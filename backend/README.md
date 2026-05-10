# README.md
# Port Management Backend

This repository contains a lightweight FastAPI backend for managing ship schedules
and port operations.  It demonstrates a clean architecture with separate
layers for API, services, and database models.

## Features

- CRUD operations for ships
- SQLite database (easy to swap for PostgreSQL)
- Docker support
- FastAPI with automatic OpenAPI docs

## Getting Started

```bash
# Clone the repo
git clone https://github.com/your-org/port-management-backend.git
cd port-management-backend

# Create a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.  Swagger UI can be
accessed at `http://localhost:8000/docs`.

## Docker

```bash
docker build -t port-management-backend .
docker run -p 8000:8000 port-management-backend
```

## Environment Variables

- `DATABASE_URL`: Database connection string.  Defaults to a local SQLite file.

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   └── ship.py
│   ├── models/
│   │   ├── ship.py
│   │   └── ship_db.py
│   ├── services/
│   │   └── ship_service.py
│   ├── database.py
│   └── main.py
├── Dockerfile
├── requirements.txt
└── README.md
```
