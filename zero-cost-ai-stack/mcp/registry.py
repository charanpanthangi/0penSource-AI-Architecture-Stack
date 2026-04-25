from __future__ import annotations

from collections.abc import Callable

from mcp import tools


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Callable] = {
            "search_docs": tools.search_docs,
            "query_sql": tools.query_sql,
            "run_python": tools.run_python,
            "read_file": tools.read_file,
            "write_file": tools.write_file,
            "web_lookup": tools.web_lookup,
            "vector_search": tools.vector_search,
        }

    def list_tools(self) -> list[str]:
        return sorted(self._tools.keys())

    def run(self, name: str, **params):
        if name not in self._tools:
            raise ValueError(f"Unknown tool '{name}'")
        return self._tools[name](**params)
