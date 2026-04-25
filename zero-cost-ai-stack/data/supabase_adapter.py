from __future__ import annotations

import os


class SupabaseAdapter:
    def __init__(self) -> None:
        self.url = os.getenv("SUPABASE_URL", "")
        self.key = os.getenv("SUPABASE_KEY", "")

    @property
    def enabled(self) -> bool:
        return bool(self.url and self.key)

    def status(self) -> dict[str, str | bool]:
        return {"enabled": self.enabled, "url": self.url or "not-configured"}
