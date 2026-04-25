from __future__ import annotations

from mcp.registry import ToolRegistry


class ToolAgent:
    def __init__(self) -> None:
        self.registry = ToolRegistry()

    def run(self, tool_name: str, params: dict) -> dict:
        return self.registry.run(tool_name, **params)
