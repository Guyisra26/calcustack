from logging_config import create_logger
import logging
import os
from db.postgres_repo import PostgresRepo
from db.mongo_repo import MongoRepo


# Global request counter
request_counter = {"count": 0}

# Loggers
request_logger = create_logger(
    name="request-logger",
    filename="requests.log",
    level=logging.INFO,
    to_stdout=True
)

stack_logger = create_logger(
    name="stack-logger",
    filename="stack.log",
    level=logging.INFO
)

independent_logger = create_logger(
    name="independent-logger",
    filename="independent.log",
    level=logging.DEBUG
)

# =========================
# Database (Postgres)
# =========================
POSTGRES_URL = os.getenv(
    "POSTGRES_URL",
    "postgresql+psycopg2://postgres:docker@localhost:5432/operations"
)

MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb://localhost:27017"
)

postgres_repo = PostgresRepo(POSTGRES_URL)
mongo_repo = MongoRepo(MONGO_URL)


