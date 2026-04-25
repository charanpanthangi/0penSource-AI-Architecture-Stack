from __future__ import annotations

import time
import uuid
from collections import deque
from dataclasses import dataclass, asdict


@dataclass
class TraceEvent:
    trace_id: str
    name: str
    duration_ms: float
    meta: dict


class TraceStore:
    def __init__(self, max_items: int = 500) -> None:
        self._events: deque[TraceEvent] = deque(maxlen=max_items)

    def record(self, name: str, start_time: float, meta: dict | None = None) -> str:
        trace_id = str(uuid.uuid4())
        duration_ms = (time.time() - start_time) * 1000
        self._events.append(TraceEvent(trace_id, name, duration_ms, meta or {}))
        return trace_id

    def list_events(self) -> list[dict]:
        return [asdict(e) for e in reversed(self._events)]
