from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class WorkflowState:
    query: str
    route: str = "chat"
    answer: str = ""
    model_used: str = ""
    sources: list[str] = field(default_factory=list)
