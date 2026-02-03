# db/postgres_repo.py
from __future__ import annotations

import json
from typing import Optional, List

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from models.schames import (FlavorEnum)


class PostgresRepo:
    def __init__(self, postgres_url: str):
        self.engine: Engine = create_engine(postgres_url, pool_pre_ping=True)

    def insert_operation(self, flavor: FlavorEnum, operation: str, result: int, arguments: list[int]) -> int:
        args_json = json.dumps(arguments)

        with self.engine.begin() as conn:
            conn.execute(text("LOCK TABLE operations IN EXCLUSIVE MODE"))

            next_id = conn.execute(
                text("SELECT COALESCE(MAX(rawid), 0) + 1 AS next_id FROM operations")
            ).scalar_one()

            conn.execute(
                text("""
                    INSERT INTO operations (rawid, flavor, operation, result, arguments)
                    VALUES (:rawid, :flavor, :operation, :result, :arguments)
                """),
                {
                    "rawid": int(next_id),
                    "flavor": flavor.value,
                    "operation": operation,
                    "result": int(result),
                    "arguments": args_json,
                },
            )

        return int(next_id)

    def fetch_history(self, flavor: Optional[FlavorEnum] = None) -> List[dict]:
        sql = "SELECT rawid, flavor, operation, result, arguments FROM operations"
        params = {}

        if flavor is not None:
            sql += " WHERE flavor = :flavor"
            params["flavor"] = flavor.value

        sql += " ORDER BY rawid ASC"

        with self.engine.connect() as conn:
            rows = conn.execute(text(sql), params).mappings().all()

        return [
            {
                "id": int(r["rawid"]),
                "flavor": r["flavor"],
                "operation": r["operation"],
                "result": int(r["result"]),
                "arguments": json.loads(r["arguments"]),
            }
            for r in rows
        ]

    def delete_by_rawid(self, rawid: int) -> None:
        with self.engine.begin() as conn:
            conn.execute(
                text("DELETE FROM operations WHERE rawid = :rawid"),
                {"rawid": int(rawid)}
            )


    def ping(self) -> None:
        with self.engine.connect() as conn:
            conn.execute(text("SELECT 1"))
