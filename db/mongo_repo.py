from __future__ import annotations

import json
from typing import Optional

from pymongo import MongoClient, ReturnDocument
from pymongo.collection import Collection

from models.schames import FlavorEnum

class MongoRepo:
    def __init__(self, mongo_url: str, db_name: str = "calculator", collection_name: str = "calculator"):
        self.client = MongoClient(mongo_url)
        self.db = self.client[db_name]
        self.col: Collection = self.db[collection_name]
        self.counters: Collection = self.db["_counters"]

    def ping(self)-> None:
        self.client.admin.command('ping')

    def _next_rawid(self) -> int:
        doc = self.counters.find_one_and_update(
            {"_id": "operations_rawid"},
            {"$inc": {"seq": 1}},
            upsert=True,
            return_document=ReturnDocument.AFTER,
        )
        return int(doc["seq"])

    def insert_operation(self,rawid: int, flavor: FlavorEnum, operation: str, result: int, arguments: list[int]) -> int:
        self.col.insert_one({
            "rawid": int(rawid),
            "flavor": flavor.value,
            "operation": operation,
            "result": int(result),
            "arguments": json.dumps(arguments),
        })
        return int(rawid)

    def fetch_history(self, flavor: Optional[FlavorEnum] = None) -> list[dict]:
        q = {}
        if flavor is not None:
            q["flavor"] = flavor.value

        docs = self.col.find(q).sort("rawid", 1)
        out = []
        for doc in docs:
            out.append({
                "id": int(doc["rawid"]),
                "flavor": doc["flavor"],
                "operation": doc["operation"],
                "result": int(doc["result"]),
                "arguments": json.loads(doc["arguments"]),
            })
        return out




