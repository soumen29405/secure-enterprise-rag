# Security architecture
Verified JWT -> query guardrail -> query embedding -> pgvector cosine retrieval with tenant and role predicates -> context guardrail -> OpenAI generation -> response with source IDs.

Authorization predicates execute inside SQL before results leave the database. The ingestion CLI is an administrator operation, not an API endpoint. Use a trusted ingestion pipeline to assign tenant and role metadata.

Limitations: shared DB credentials do not provide database row-level security; use separate least-privilege ingestion and read roles, TLS, secret management, RLS where appropriate, authenticated IdP tokens with asymmetric verification and key rotation, rate limits, audit logging and provider data-governance review for production. Context rules are a baseline and do not guarantee injection resistance. Source IDs are returned but generated citations are not independently validated. No output PII filter or document parser is included.
