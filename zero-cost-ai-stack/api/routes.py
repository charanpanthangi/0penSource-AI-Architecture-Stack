from __future__ import annotations

import logging
import time
import uuid
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

from api.schemas import AgentRunRequest, ChatRequest, ChatResponse, RAGQueryRequest, ToolRunRequest, UploadResponse
from mcp.registry import ToolRegistry
from observability.phoenix_adapter import PhoenixAdapter
from observability.tracing import TraceStore
from orchestration.langgraph_flow import StackOrchestrator
from rag.ingest import IngestService

logger = logging.getLogger(__name__)
router = APIRouter()

orchestrator = StackOrchestrator()
ingester = IngestService(orchestrator.store)
tools = ToolRegistry()
traces = TraceStore()
phoenix = PhoenixAdapter()


@router.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "zero-cost-ai-stack"}


@router.get("/models")
def models() -> dict:
    try:
        return {"models": orchestrator.llm.list_models()}
    except Exception as exc:
        logger.warning("Failed to fetch models: %s", exc)
        return {"models": ["llama3", "gemma", "mistral"], "warning": str(exc)}


@router.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    start = time.time()
    state = orchestrator.run(payload.query, model=payload.model, workflow_hint=payload.workflow)
    trace_id = traces.record("chat", start, {"route": state.route})
    return ChatResponse(
        answer=state.answer,
        route=state.route,
        model_used=state.model_used,
        sources=state.sources,
        trace_id=trace_id,
    )


@router.post("/rag/query")
def rag_query(payload: RAGQueryRequest) -> dict:
    start = time.time()
    result = orchestrator.rag_agent.run(payload.query, model=payload.model, top_k=payload.top_k)
    trace_id = traces.record("rag_query", start, {"top_k": payload.top_k})
    return {**result, "trace_id": trace_id}


@router.post("/upload", response_model=UploadResponse)
async def upload(file: UploadFile = File(...)) -> UploadResponse:
    upload_dir = Path("uploads")
    upload_dir.mkdir(parents=True, exist_ok=True)
    filename = f"{uuid.uuid4()}-{file.filename}"
    path = upload_dir / filename
    content = await file.read()
    path.write_bytes(content)
    chunk_count = ingester.ingest_file(str(path))
    return UploadResponse(filename=file.filename or filename, stored_path=str(path), ingested_chunks=chunk_count)


@router.post("/agent/run")
def agent_run(payload: AgentRunRequest) -> dict:
    state = orchestrator.run(payload.query, model=payload.model, workflow_hint=payload.workflow)
    return {
        "answer": state.answer,
        "route": state.route,
        "sources": state.sources,
        "model_used": state.model_used,
    }


@router.post("/tools/run")
def run_tool(payload: ToolRunRequest) -> dict:
    try:
        return {"tool": payload.name, "result": tools.run(payload.name, **payload.params)}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/traces")
def get_traces() -> dict:
    events = traces.list_events()
    return {"events": events, "phoenix": phoenix.emit({"count": len(events)})}
