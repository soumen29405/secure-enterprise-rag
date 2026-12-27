# Architecture
User query -> Input inspection -> Authorization-scoped retrieval -> Context inspection -> Extractive response with source IDs.

The demo uses a caller-supplied role for testing only. Production requires verified identity, server-side authorization before vector retrieval, tenant isolation, document ACLs, trusted ingestion, and audit logging. No real LLM, vector database, identity provider, or persistent store is implemented.

Threats: direct injection, indirect document injection, unauthorized document access. Pattern matching can miss novel or encoded attacks. Source IDs identify documents, not proof of truth.
