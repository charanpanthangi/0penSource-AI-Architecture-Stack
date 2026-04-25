from __future__ import annotations

from agents.analytics_agent import AnalyticsAgent
from agents.code_agent import CodeAgent
from agents.rag_agent import RAGAgent
from agents.tool_agent import ToolAgent
from llm.ollama_client import OllamaClient
from llm.prompt_manager import PromptManager
from orchestration.router import DecisionRouter
from orchestration.state import WorkflowState
from rag.retrieve import RetrievalService
from vectorstores.chroma_store import load_store


class StackOrchestrator:
    def __init__(self) -> None:
        self.router = DecisionRouter()
        self.store = load_store()
        self.retrieval = RetrievalService(self.store)
        self.rag_agent = RAGAgent(self.retrieval)
        self.analytics_agent = AnalyticsAgent()
        self.tool_agent = ToolAgent()
        self.code_agent = CodeAgent()
        self.llm = OllamaClient()

    def run(self, query: str, model: str | None = None, workflow_hint: str | None = None) -> WorkflowState:
        state = WorkflowState(query=query)
        state.route = self.router.decide(query, workflow_hint)

        if state.route == "rag":
            result = self.rag_agent.run(query, model=model)
            state.answer = result["answer"]
            state.sources = result.get("sources", [])
            state.model_used = result["model_used"]
            return state

        if state.route == "analytics":
            result = self.analytics_agent.run(query)
            state.answer = str(result)
            state.model_used = "duckdb"
            return state

        if state.route == "code":
            result = self.code_agent.run(query)
            state.answer = str(result)
            state.model_used = "internal-code-agent"
            return state

        if state.route == "tools":
            result = self.tool_agent.run("web_lookup", {"query": query})
            state.answer = str(result)
            state.model_used = "mcp-tools"
            return state

        prompt = PromptManager.for_chat(query)
        answer, model_used = self.llm.generate(prompt, model=model)
        state.answer = answer
        state.model_used = model_used
        return state
