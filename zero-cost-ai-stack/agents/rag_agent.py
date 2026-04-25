from __future__ import annotations

from llm.ollama_client import OllamaClient
from llm.prompt_manager import PromptManager
from rag.retrieve import RetrievalService


class RAGAgent:
    def __init__(self, retrieval: RetrievalService) -> None:
        self.retrieval = retrieval
        self.llm = OllamaClient()

    def run(self, query: str, model: str | None = None, top_k: int = 4) -> dict:
        docs = self.retrieval.query(query, top_k=top_k)
        context = "\n\n".join(d.get("text", "") for d in docs)
        prompt = PromptManager.for_rag(query, context)
        answer, model_used = self.llm.generate(prompt=prompt, model=model)
        sources = sorted({d.get("source", "unknown") for d in docs})
        return {"answer": answer, "sources": sources, "model_used": model_used}
