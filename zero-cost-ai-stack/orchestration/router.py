from __future__ import annotations

from agents.planner_agent import PlannerAgent


class DecisionRouter:
    def __init__(self) -> None:
        self.planner = PlannerAgent()

    def decide(self, query: str, workflow_hint: str | None = None) -> str:
        if workflow_hint:
            return workflow_hint
        return self.planner.route(query)
