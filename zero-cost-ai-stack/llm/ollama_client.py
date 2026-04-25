from __future__ import annotations

import logging
import os
from collections.abc import Iterator

import requests

from llm.model_registry import ModelRegistry

logger = logging.getLogger(__name__)


class OllamaClient:
    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.registry = ModelRegistry()

    def generate(self, prompt: str, model: str | None = None, temperature: float = 0.2) -> tuple[str, str]:
        for candidate in self.registry.resolve(model):
            try:
                payload = {
                    "model": candidate,
                    "prompt": prompt,
                    "options": {"temperature": temperature},
                    "stream": False,
                }
                response = requests.post(f"{self.base_url}/api/generate", json=payload, timeout=90)
                response.raise_for_status()
                data = response.json()
                return data.get("response", ""), candidate
            except Exception as exc:
                logger.warning("Model '%s' failed: %s", candidate, exc)
        raise RuntimeError("All configured models failed to respond.")

    def stream_generate(
        self,
        prompt: str,
        model: str | None = None,
        temperature: float = 0.2,
    ) -> Iterator[str]:
        candidates = self.registry.resolve(model)
        payload = {
            "model": candidates[0],
            "prompt": prompt,
            "options": {"temperature": temperature},
            "stream": True,
        }
        with requests.post(f"{self.base_url}/api/generate", json=payload, stream=True, timeout=180) as r:
            r.raise_for_status()
            for line in r.iter_lines(decode_unicode=True):
                if line:
                    yield line

    def list_models(self) -> list[str]:
        response = requests.get(f"{self.base_url}/api/tags", timeout=30)
        response.raise_for_status()
        models = response.json().get("models", [])
        return [m.get("name", "") for m in models if m.get("name")]
