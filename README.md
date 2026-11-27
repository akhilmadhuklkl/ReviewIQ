# ReviewIQ

**Intelligent Code Review. Smarter Engineering.**

ReviewIQ is an AI-powered GitHub Pull Request review and risk-intelligence platform. It combines deterministic code analysis with specialized AI agents to identify code-quality issues, security vulnerabilities, missing tests, and merge risks.

## What it will do

- Connect securely to GitHub repositories.
- Analyze Pull Requests and code diffs.
- Detect bugs, code smells, security risks, and testing gaps.
- Verify important findings to reduce false positives.
- Calculate a Pull Request risk score.
- Explain findings with evidence and recommendations.
- Present results in a developer-friendly dashboard.
- Optionally publish approved review comments to GitHub.

## Planned technology

Angular, TypeScript, Python, FastAPI, LangGraph, Pydantic, PostgreSQL, Redis/Celery, GitHub App integration, Docker, and GitHub Actions.

## Documentation

The complete project documentation is available in [`docs/`](docs/), including the product requirements, system architecture, agentic AI architecture, AI/LLM specification, API design, security, testing, deployment, roadmap, and repository structure.

## Project status

This repository currently contains the v0.1 planning baseline. The recommended implementation path is to build the MVP first: GitHub authentication, Pull Request ingestion, one review workflow, structured findings, risk scoring, and a basic dashboard.

## MVP acceptance criteria

MVP 1.0 is complete when a user can authenticate with GitHub, select an authorized repository and Pull Request, start a review, and view evidence-backed findings with a risk score in the dashboard.

## Local setup baseline

1. Copy `.env.example` to `.env` and fill in local values.
2. Start PostgreSQL and Redis with `docker compose up -d`.
3. Build the backend and frontend incrementally according to the roadmap in `docs/14-Implementation-Roadmap.md`.

The current repository contains planning and setup scaffolding. Application code and credentials are intentionally not included yet.

## License

To be decided before the first public release.
