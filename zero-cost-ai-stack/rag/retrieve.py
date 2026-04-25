from __future__ import annotations

from rag.rerank import rerank
from vectorstores.chroma_store import InMemoryChromaStore


class RetrievalService:
    def __init__(self, store: InMemoryChromaStore) -> None:
        self.store = store

    def query(self, query: str, top_k: int = 4) -> list[dict]:
        docs = self.store.search(query, top_k=max(top_k * 2, 4))
        return rerank(query, docs, top_k=top_k)
