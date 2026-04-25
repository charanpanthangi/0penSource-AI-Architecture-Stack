from __future__ import annotations

import requests
import streamlit as st

API_BASE = st.secrets.get("api_base", "http://localhost:8000") if hasattr(st, "secrets") else "http://localhost:8000"

st.set_page_config(page_title="zero-cost-ai-stack", layout="wide")
st.title("zero-cost-ai-stack")
st.caption("Chat + RAG + Agent workflows on a local-first open stack")

with st.sidebar:
    st.header("Controls")
    model = st.selectbox("Model", ["llama3", "gemma", "mistral"])
    workflow = st.selectbox("Workflow", ["auto", "chat", "rag", "analytics", "code", "tools"])
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.2, step=0.1)

uploaded = st.file_uploader("Upload document", type=["txt", "md", "pdf", "docx"])
if uploaded:
    files = {"file": (uploaded.name, uploaded.getvalue())}
    res = requests.post(f"{API_BASE}/upload", files=files, timeout=120)
    st.success(f"Uploaded: {res.json()}")

query = st.text_area("Ask anything", placeholder="Summarize uploaded docs or request code help")
if st.button("Run") and query.strip():
    payload = {
        "query": query,
        "model": model,
        "workflow": None if workflow == "auto" else workflow,
        "temperature": temperature,
    }
    result = requests.post(f"{API_BASE}/chat", json=payload, timeout=180).json()
    st.subheader("Answer")
    st.write(result.get("answer"))

    st.subheader("Meta")
    st.json({k: result.get(k) for k in ["route", "model_used", "sources", "trace_id"]})

if st.button("Refresh traces"):
    traces = requests.get(f"{API_BASE}/traces", timeout=30).json()
    st.subheader("Recent Traces")
    st.json(traces)
