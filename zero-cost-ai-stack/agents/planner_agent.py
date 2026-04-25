from __future__ import annotations


class PlannerAgent:
    def route(self, query: str) -> str:
        q = query.lower()
        if any(k in q for k in ["summarize", "document", "pdf", "doc"]):
            return "rag"
        if any(k in q for k in ["sql", "trend", "analytics", "sales", "dashboard"]):
            return "analytics"
        if any(k in q for k in ["code", "script", "debug", "refactor", "python"]):
            return "code"
        if any(k in q for k in ["latest", "web", "internet", "news"]):
            return "tools"
        return "chat"
