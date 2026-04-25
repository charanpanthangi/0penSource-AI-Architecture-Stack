from __future__ import annotations

import logging
import os
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


@dataclass
class InMemoryChromaStore:
    _rows: list[dict] = field(default_factory=list)

    def add(self, docs: list[dict]) -> int:
        self._rows.extend(docs)
        return len(docs)

    def search(self, query: str, top_k: int = 4) -> list[dict]:
        query_lower = query.lower()
        scored = [
            (1 if query_lower in d.get("text", "").lower() else 0, d)
            for d in self._rows
        ]
        ranked = [d for _, d in sorted(scored, key=lambda x: x[0], reverse=True)]
        return ranked[:top_k]


def load_store() -> InMemoryChromaStore:
    path = os.getenv("CHROMA_PATH", "./.chroma")
    logger.info("Using Chroma path: %s (in-memory fallback in this template)", path)
    return InMemoryChromaStore()
