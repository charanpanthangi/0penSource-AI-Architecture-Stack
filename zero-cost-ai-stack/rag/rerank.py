from __future__ import annotations


def rerank(query: str, docs: list[dict], top_k: int = 4) -> list[dict]:
    q_terms = {t.lower() for t in query.split()}

    def score(doc: dict) -> int:
        text = str(doc.get("text", "")).lower()
        return sum(1 for term in q_terms if term in text)

    return sorted(docs, key=score, reverse=True)[:top_k]
