from __future__ import annotations

import os

import duckdb


class DuckDBManager:
    def __init__(self, db_path: str | None = None) -> None:
        self.db_path = db_path or os.getenv("DUCKDB_PATH", "./data/analytics.duckdb")

    def query(self, sql: str) -> list[dict]:
        conn = duckdb.connect(self.db_path)
        try:
            result = conn.execute(sql).fetchdf()
            return result.to_dict(orient="records")
        finally:
            conn.close()
