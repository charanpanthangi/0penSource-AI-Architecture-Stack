from __future__ import annotations

from data.duckdb_manager import DuckDBManager


class AnalyticsAgent:
    def __init__(self) -> None:
        self.duckdb = DuckDBManager()

    def run(self, query: str) -> dict:
        sql = (
            "SELECT DATE '2026-01-01' + i AS day, (i * 7) % 31 AS value "
            "FROM range(30) t(i) ORDER BY day"
        )
        rows = self.duckdb.query(sql)
        return {"message": f"Analytics task for '{query}'", "rows": rows[:10]}
