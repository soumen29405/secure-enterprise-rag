# Secure Enterprise RAG

A Python/FastAPI prototype demonstrating document-level role-based access control, lexical retrieval, prompt-injection inspection, and extractive responses with source IDs.

## Quick start (Python 3.10+)
```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs.

Example:
```bash
curl -X POST http://127.0.0.1:8000/query -H "Content-Type: application/json" -d '{"query":"security review","role":"employee"}'
```

## Scope
Uses in-memory sample documents, lexical token-overlap retrieval and deterministic rules. It does not call an LLM, create embeddings, connect to a vector database, or authenticate users. Roles supplied in requests are for demonstration only and must never be trusted in production. Use verified identity, server-side ACL filtering, tenant isolation, output validation and audit logging before deployment.
