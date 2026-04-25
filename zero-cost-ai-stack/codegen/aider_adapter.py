from __future__ import annotations

import shutil


class AiderAdapter:
    def is_available(self) -> bool:
        return shutil.which("aider") is not None

    def suggest(self, prompt: str) -> str:
        if self.is_available():
            return f"Aider is available. Prompt ready: {prompt}"
        return "Aider not installed; using internal code scaffold path."
