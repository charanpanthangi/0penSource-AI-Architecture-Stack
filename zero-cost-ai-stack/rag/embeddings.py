from __future__ import annotations

import hashlib


def pseudo_embedding(text: str, dim: int = 32) -> list[float]:
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    values = [b / 255.0 for b in digest]
    while len(values) < dim:
        values += values
    return values[:dim]
