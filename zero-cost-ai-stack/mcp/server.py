from __future__ import annotations

from mcp.registry import ToolRegistry


class MCPServer:
    def __init__(self) -> None:
        self.registry = ToolRegistry()

    def describe(self) -> dict:
        return {
            "name": "internal-mcp-server",
            "tools": self.registry.list_tools(),
        }
