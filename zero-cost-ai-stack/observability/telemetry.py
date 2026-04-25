from __future__ import annotations

import os


class TelemetryConfig:
    @property
    def otel_enabled(self) -> bool:
        return os.getenv("OTEL_ENABLED", "false").lower() == "true"

    @property
    def phoenix_enabled(self) -> bool:
        return os.getenv("PHOENIX_ENABLED", "false").lower() == "true"
