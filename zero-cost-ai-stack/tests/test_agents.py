from agents.planner_agent import PlannerAgent


def test_planner_routes() -> None:
    planner = PlannerAgent()
    assert planner.route("summarize this pdf") == "rag"
    assert planner.route("build python script") == "code"
