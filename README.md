# Secure Enterprise RAG v2
Vector-based retrieval with PostgreSQL/pgvector, OpenAI embeddings and generation, server-side JWT verification, tenant/role-filtered SQL retrieval, input/context inspection and source IDs.

## Prerequisites
Python 3.10+, Docker Compose, OpenAI API key. Embedding column is fixed at 1536 dimensions: use a compatible model or migrate schema when changing dimensions.

## Local setup
```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d
```
Copy `.env.example` to `.env`. Set OPENAI_API_KEY and a long random JWT_SECRET. The application reads environment variables; export them or use `python-dotenv` manually. Example PowerShell:
```powershell
Get-Content .env | ForEach-Object { if ($_ -match '^([^=]+)=(.*)$') { [Environment]::SetEnvironmentVariable($matches[1],$matches[2]) } }
python -m app.ingest data/sample.jsonl
$token = python -m app.dev_token employee demo
uvicorn app.main:app --reload
```
In another terminal use `/docs` with the bearer token, or:
```powershell
Invoke-RestMethod http://127.0.0.1:8000/query -Method Post -Headers @{Authorization="Bearer $token"} -ContentType "application/json" -Body '{"query":"security incident response"}'
```
Run `python -m pytest`.

## Security
The API ignores caller-supplied roles and uses verified token claims. The local token script is for demonstration only, not an identity provider. Ingestion is a trusted administrator CLI. Do not expose the demo configuration publicly. See docs/architecture.md for production requirements. Live integration requires PostgreSQL and OpenAI credentials; unit tests do not validate external services.
