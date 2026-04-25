from __future__ import annotations

import logging
from pathlib import Path

from rag.chunking import simple_chunk
from rag.embeddings import pseudo_embedding
from vectorstores.chroma_store import InMemoryChromaStore

logger = logging.getLogger(__name__)


class IngestService:
    def __init__(self, store: InMemoryChromaStore) -> None:
        self.store = store

    def ingest_file(self, path: str) -> int:
        file_path = Path(path)
        suffix = file_path.suffix.lower()
        text = self._read_text(file_path, suffix)
        chunks = simple_chunk(text)
        rows = [
            {
                "id": f"{file_path.name}-{idx}",
                "source": file_path.name,
                "text": chunk,
                "embedding": pseudo_embedding(chunk),
            }
            for idx, chunk in enumerate(chunks)
        ]
        count = self.store.add(rows)
        logger.info("Ingested %s chunks from %s", count, file_path)
        return count

    @staticmethod
    def _read_text(file_path: Path, suffix: str) -> str:
        if suffix in {".txt", ".md", ".py", ".json", ".csv"}:
            return file_path.read_text(encoding="utf-8", errors="ignore")
        if suffix in {".pdf", ".docx"}:
            return file_path.read_bytes().decode("utf-8", errors="ignore")
        return file_path.read_text(encoding="utf-8", errors="ignore")
