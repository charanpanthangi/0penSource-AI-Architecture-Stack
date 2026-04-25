from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(slots=True)
class ModelConfig:
    default_model: str
    fallback_models: list[str]


class ModelRegistry:
    def __init__(self) -> None:
        fallback = os.getenv("FALLBACK_MODELS", "gemma,mistral")
        self.config = ModelConfig(
            default_model=os.getenv("DEFAULT_MODEL", "llama3"),
            fallback_models=[m.strip() for m in fallback.split(",") if m.strip()],
        )

    def resolve(self, requested_model: str | None) -> list[str]:
        if requested_model:
            return [requested_model, *self.config.fallback_models]
        return [self.config.default_model, *self.config.fallback_models]
