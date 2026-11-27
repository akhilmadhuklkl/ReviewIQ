# ReviewIQ — Technical Design Document

## Stack
Angular and TypeScript; Python and FastAPI; LangGraph; Pydantic; PostgreSQL; Redis/Celery; GitHub App; Docker; GitHub Actions.

## Design patterns
- Service layer for business operations.
- Repository pattern for persistence.
- Adapter pattern for LLM providers and GitHub.
- Asynchronous job pattern for reviews.
- Typed workflow state for agents.

## Error handling
Use structured errors, retries with backoff, idempotency keys for webhooks, dead-letter handling for failed jobs, and correlation IDs in logs.

## Environments
Local, staging, and production must use separate credentials and databases.
