# Kaplat Server

A REST API calculator microservice built with **FastAPI**, supporting independent and stack-based calculation modes with dual-database persistence (PostgreSQL + MongoDB).

## Features

- **Independent mode** -- stateless calculations via POST requests
- **Stack mode** -- stack-based operations (push, pop, operate, remove)
- **Dual persistence** -- operation history stored in both PostgreSQL and MongoDB
- **Structured logging** -- per-module loggers (independent, stack, requests) with runtime log-level control
- **Request tracking** -- unique request IDs and duration logging via middleware

## API Endpoints

### Calculator

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/calculator/health` | Health check |
| `POST` | `/calculator/independent/calculate` | Perform a stateless calculation |
| `GET` | `/calculator/history?persistenceMethod=...` | Retrieve operation history |

### Stack

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/calculator/stack/size` | Get current stack size |
| `PUT` | `/calculator/stack/arguments` | Push arguments onto the stack |
| `GET` | `/calculator/stack/operate?operation=...` | Pop arguments and execute operation |
| `DELETE` | `/calculator/stack/arguments?count=...` | Remove N items from the stack |

### Logging

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/logs/level?logger-name=...` | Get a logger's current level |
| `PUT` | `/logs/level?logger-name=...&logger-level=...` | Set a logger's level |

## Supported Operations

| Operation | Type | Description |
|-----------|------|-------------|
| `plus` | Binary | x + y |
| `minus` | Binary | x - y |
| `times` | Binary | x * y |
| `divide` | Binary | x / y |
| `pow` | Binary | x ^ y |
| `abs` | Unary | \|x\| |
| `fact` | Unary | x! |

## Tech Stack

- **Python 3.11**
- **FastAPI** + **Uvicorn**
- **PostgreSQL** (via SQLAlchemy + psycopg2)
- **MongoDB** (via PyMongo)
- **Docker** + **Docker Compose**

## Getting Started

### Run with Docker Compose

```bash
docker-compose up
```

This starts three services:
- **PostgreSQL** on port `5432`
- **MongoDB** on port `27017`
- **App** on port `4785` (mapped to internal `8496`)

### Run Locally

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set database URLs (requires running Postgres and Mongo instances)
export POSTGRES_URL="postgresql+psycopg2://postgres:docker@localhost:5432/operations"
export MONGO_URL="mongodb://localhost:27017"

# Start the server
python server.py
```

The server starts on `http://localhost:8496`.

## Project Structure

```
kaplat_server/
├── server.py               # Entry point -- starts Uvicorn
├── main.py                 # FastAPI app setup & router registration
├── init_services.py        # Global services (loggers, DB repos, counter)
├── operations.py           # Calculator business logic
├── logging_config.py       # Logging configuration
├── request_middleware.py   # Request ID & duration middleware
├── routes/
│   ├── calculator.py       # Independent calculation endpoints
│   ├── stack.py            # Stack operation endpoints
│   └── logs.py             # Log level control endpoints
├── handlers/
│   ├── history_handler.py  # Operation history persistence
│   ├── stack_handler.py    # In-memory stack data structure
│   └── exception_handlers.py
├── models/
│   └── schames.py          # Pydantic schemas & enums
├── db/
│   ├── postgres_repo.py    # PostgreSQL data access layer
│   └── mongo_repo.py       # MongoDB data access layer
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```