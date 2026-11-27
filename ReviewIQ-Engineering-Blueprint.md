# ReviewIQ — Engineering Blueprint

ReviewIQ connects to GitHub, ingests pull requests, combines deterministic static analysis with specialized AI agents, verifies important findings, calculates merge risk, and presents actionable results in a dashboard.

## Baseline architecture
Angular + TypeScript frontend; Python + FastAPI backend; LangGraph workflow; Pydantic structured output; PostgreSQL; Redis/Celery; GitHub App; Docker; GitHub Actions.

## Agent workflow
Ingest PR → build context → run code-quality, security, and test agents → verify high-risk findings → calculate risk → generate summary → display or publish approved results.

## Delivery strategy
Build the MVP first: GitHub authentication, PR ingestion, one review workflow, findings, risk score, and dashboard. Add specialized agents, comments, RAG, billing, and enterprise capabilities only after the core workflow is reliable.

## Important constraints
Protect source code, validate every model response, cite evidence, monitor cost and quality, and treat all AI output as advisory until verified.
