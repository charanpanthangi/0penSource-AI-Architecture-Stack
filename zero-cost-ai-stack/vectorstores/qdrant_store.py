from __future__ import annotations

import logging

logger = logging.getLogger(__name__)


class QdrantStoreAdapter:
    def __init__(self, enabled: bool = False) -> None:
        self.enabled = enabled

    def upsert(self, points: list[dict]) -> int:
        if not self.enabled:
            logger.info("Qdrant adapter disabled; skipping upsert")
            return 0
        return len(points)

    def query(self, query_text: str, top_k: int = 4) -> list[dict]:
        if not self.enabled:
            return []
        return [{"text": f"Qdrant placeholder result for: {query_text}", "score": 0.5}][:top_k]
