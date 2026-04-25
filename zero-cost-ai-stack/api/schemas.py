from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    query: str = Field(..., min_length=1)
    model: str | None = None
    temperature: float = 0.2
    workflow: str | None = None
    session_id: str | None = None


class ChatResponse(BaseModel):
    answer: str
    route: str
    model_used: str
    sources: list[str] = []
    trace_id: str | None = None


class RAGQueryRequest(BaseModel):
    query: str
    top_k: int = 4
    model: str | None = None


class ToolRunRequest(BaseModel):
    name: str
    params: dict[str, Any] = {}


class AgentRunRequest(BaseModel):
    query: str
    workflow: str | None = None
    model: str | None = None


class UploadResponse(BaseModel):
    filename: str
    stored_path: str
    ingested_chunks: int
