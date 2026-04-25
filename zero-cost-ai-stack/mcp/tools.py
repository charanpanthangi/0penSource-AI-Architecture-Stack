from __future__ import annotations

import subprocess
from pathlib import Path

from data.duckdb_manager import DuckDBManager


def search_docs(query: str) -> dict:
    return {"result": f"search_docs matched query='{query}'"}


def query_sql(sql: str) -> dict:
    rows = DuckDBManager().query(sql)
    return {"rows": rows}


def run_python(code: str) -> dict:
    proc = subprocess.run(["python", "-c", code], capture_output=True, text=True, check=False)
    return {"stdout": proc.stdout, "stderr": proc.stderr, "returncode": proc.returncode}


def read_file(path: str) -> dict:
    return {"path": path, "content": Path(path).read_text(encoding="utf-8")}


def write_file(path: str, content: str) -> dict:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return {"path": path, "bytes": len(content.encode("utf-8"))}


def web_lookup(query: str) -> dict:
    return {"result": f"web lookup placeholder for '{query}'. Integrate real provider here."}


def vector_search(query: str) -> dict:
    return {"result": f"vector search placeholder for '{query}'"}
