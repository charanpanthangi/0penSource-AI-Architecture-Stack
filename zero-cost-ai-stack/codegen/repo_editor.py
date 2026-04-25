from __future__ import annotations

from pathlib import Path


class RepoEditor:
    def read(self, path: str) -> str:
        return Path(path).read_text(encoding="utf-8")

    def append(self, path: str, content: str) -> str:
        target = Path(path)
        original = target.read_text(encoding="utf-8") if target.exists() else ""
        target.write_text(original + content, encoding="utf-8")
        return str(target)
