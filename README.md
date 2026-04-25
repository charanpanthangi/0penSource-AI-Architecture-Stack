# zero-cost-ai-stack

A production-ready, modular AI platform built with free/open-source components: local LLM inference via Ollama, LangGraph-style orchestration, RAG, MCP-compatible tools, code generation adapters, observability, and deploy-anywhere packaging.

## Why a zero-cost open stack

- **No API lock-in:** default local inference with Ollama.
- **Composable architecture:** API, orchestration, RAG, tools, and frontend are separated.
- **Bring your own infra:** run on laptop, Docker, VM, or cloud.
- **Transparent operations:** built-in tracing and logs.

## Architecture

```mermaid
flowchart TD
    UI[Frontend\nStreamlit / Next.js placeholder] --> API[FastAPI API Layer]
    API --> Router[Decision Router]
    Router -->|direct| LLM[Ollama Client]
    Router -->|rag| RAG[RAG Pipeline\nLlamaIndex + Chroma]
    Router -->|tools| MCP[MCP Tool Registry]
    Router -->|code| CODE[Code Agent]
    Router -->|analytics| DATA[DuckDB + SQLite]

    RAG --> VS[Vector Stores\nChroma / Qdrant adapter]
    API --> OBS[OpenTelemetry + Phoenix adapter]
```

## Features implemented

- FastAPI endpoints: `/health`, `/chat`, `/rag/query`, `/upload`, `/agent/run`, `/tools/run`, `/models`, `/traces`.
- Local-first LLM layer using Ollama with model routing (`llama3`, `gemma`, `mistral`) and fallback.
- Agent routing engine for direct chat, RAG, analytics, code generation, and MCP tool execution.
- RAG ingestion + retrieval pipeline (TXT/MD and optional PDF/DOCX if loaders are installed).
- MCP-style internal tool server with clean registry.
- Data managers for SQLite + DuckDB + optional Supabase adapter.
- Streamlit frontend with chat, upload, model/workflow selectors, trace panel.
- OpenTelemetry-friendly tracing abstraction and Phoenix hooks.
- Dockerfile and compose setup for one-command startup.

## Repository layout

```text
zero-cost-ai-stack/
├── README.md
├── requirements.txt
├── pyproject.toml
├── docker-compose.yml
├── .env.example
├── frontend/
│   ├── nextjs_app/
│   └── streamlit_app/
├── api/
├── agents/
├── orchestration/
├── llm/
├── rag/
├── vectorstores/
├── mcp/
├── data/
├── codegen/
├── observability/
├── deployment/
├── configs/
├── notebooks/
└── tests/
```

## Setup

### 1) Python environment

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
```

### 2) Install and run Ollama

1. Install Ollama: https://ollama.com/download
2. Pull models:

```bash
ollama pull llama3
ollama pull gemma
ollama pull mistral
```

3. Ensure Ollama server is running (default `http://localhost:11434`).

### 3) Configure

```bash
cp .env.example .env
```

Update model defaults and paths as needed.

## Run API

```bash
uvicorn api.main:app --reload --port 8000
```

## Run frontend (Streamlit)

```bash
streamlit run frontend/streamlit_app/app.py
```

## Run with Docker

```bash
docker compose up --build
```

This starts API and Streamlit services.

## Example prompts

- "Summarize the uploaded PDF and cite sources."
- "Build a Python script that scrapes CSV exports and validates schema."
- "Run analytics on daily sales grouped by week."
- "What are the latest AI trends? Use tools if needed."

## Phased implementation status

- ✅ Phase 1: API + Ollama + basic chat
- ✅ Phase 2: RAG + file upload
- ✅ Phase 3: Router-driven agent workflows
- ✅ Phase 4: MCP tool registry + execution
- ✅ Phase 5: Frontend + observability wiring

## Screenshots

- `docs/screenshots/chat-ui.png` (placeholder)
- `docs/screenshots/traces-panel.png` (placeholder)

## Roadmap

- Add real LangGraph graph object execution for branching + retries.
- Add auth/multi-user sessions.
- Add Slack/Teams adapters.
- Add SQL dashboard and visualization agent.
- Add production-ready eval harness and guardrails.
