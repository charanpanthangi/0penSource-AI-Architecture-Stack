from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path


class SQLiteManager:
    def __init__(self, db_path: str | None = None) -> None:
        self.db_path = db_path or os.getenv("SQLITE_PATH", "./data/app.db")
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    @contextmanager
    def connect(self):
        conn = sqlite3.connect(self.db_path)
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init_db(self) -> None:
        with self.connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS chat_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT,
                    query TEXT,
                    response TEXT,
                    route TEXT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

    def add_chat(self, session_id: str, query: str, response: str, route: str) -> None:
        with self.connect() as conn:
            conn.execute(
                "INSERT INTO chat_history(session_id, query, response, route) VALUES (?, ?, ?, ?)",
                (session_id, query, response, route),
            )
