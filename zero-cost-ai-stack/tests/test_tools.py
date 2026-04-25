from mcp.registry import ToolRegistry


def test_registry_lists_tools() -> None:
    registry = ToolRegistry()
    tools = registry.list_tools()
    assert "run_python" in tools
