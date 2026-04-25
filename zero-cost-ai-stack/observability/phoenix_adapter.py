from __future__ import annotations

from observability.telemetry import TelemetryConfig


class PhoenixAdapter:
    def __init__(self) -> None:
        self.config = TelemetryConfig()

    def emit(self, payload: dict) -> dict:
        if not self.config.phoenix_enabled:
            return {"status": "disabled", "payload": payload}
        return {"status": "emitted", "payload": payload}
