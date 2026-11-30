# ReviewIQ

**Intelligent Code Review. Smarter Engineering.**

ReviewIQ is an AI-powered GitHub Pull Request review and risk-intelligence platform. It combines deterministic code analysis with specialized AI agents to identify code-quality issues, security vulnerabilities, missing tests, and merge risks.

> Portfolio status: MVP 3.0 complete. The local Docker workflow is verified end to end.

## What it will do

- Connect securely to GitHub repositories.
- Analyze Pull Requests and code diffs.
- Detect bugs, code smells, security risks, and testing gaps.
- Verify important findings to reduce false positives.
- Calculate a Pull Request risk score.
- Explain findings with evidence and recommendations.
- Present results in a developer-friendly dashboard.
- Optionally publish approved review comments to GitHub.

## Technology

React, TypeScript, Python, FastAPI, LangGraph, Pydantic, PostgreSQL, Redis/Celery, GitHub App integration, Docker, and GitHub Actions.

## Documentation

The complete project documentation is available in [`docs/`](docs/), including the product requirements, system architecture, agentic AI architecture, AI/LLM specification, API design, security, testing, deployment, roadmap, and repository structure.

The portfolio demo steps and troubleshooting guide are in [`docs/55-Portfolio-Demo-Runbook.md`](docs/55-Portfolio-Demo-Runbook.md).

The expected review response is illustrated in [`docs/56-Sample-Review-Output.md`](docs/56-Sample-Review-Output.md).

## Project status

MVP 1.0 is implemented locally with a React/Vite frontend, FastAPI backend, GitHub OAuth, repository and Pull Request loading, asynchronous review jobs, Gemini-backed structured reviews, deterministic risk scoring, and a dashboard.

MVP 2.0 foundations are also in place: specialist agents, orchestration, finding verification, static-analysis adapters, approved GitHub comment publishing, observability metrics, repository context, RBAC foundations, and production hardening checks.

## MVP acceptance criteria

MVP 1.0 is complete when a user can authenticate with GitHub, select an authorized repository and Pull Request, start a review, and view evidence-backed findings with a risk score in the dashboard.

## Local setup baseline

1. Copy `.env.example` to `.env` and fill in local values.
2. Start PostgreSQL and Redis with `docker compose up -d`.
3. Start the backend and frontend according to [`docs/17-Local-Setup.md`](docs/17-Local-Setup.md).

Secrets remain local and are intentionally excluded from the repository. See [`docs/production-hardening.md`](docs/production-hardening.md) before deployment.

## Portfolio demo

To preview the application without GitHub or AI credentials, run `powershell -ExecutionPolicy Bypass -File scripts/start-portfolio.ps1`. The backend is fixed to port `18001`, the frontend is fixed to port `5174`, and the demo opens at `http://localhost:5174/?demo=1`. The demo path uses a safe local sample review and does not contact external providers.

## Architecture at a glance

```mermaid
flowchart LR
    Browser[React + TypeScript\nPort 5174] -->|OAuth, repos, PR diff| API[FastAPI\nPort 18001]
    API --> GitHub[GitHub OAuth + REST API]
    API --> Queue[Redis]
    Queue --> Worker[Celery review worker]
    Worker --> AI[Gemini provider]
    Worker --> Analysis[Specialists + static analysis\nverification + risk scoring]
    API --> Browser
    API --> DB[(PostgreSQL)]
```

## Portfolio quick start

```powershell
docker compose -f docker-compose.portfolio.yml up --build -d
```

Open `http://localhost:5174`. Stop the stack with:

```powershell
docker compose -f docker-compose.portfolio.yml down
```

The complete walkthrough and troubleshooting guide are in [`docs/55-Portfolio-Demo-Runbook.md`](docs/55-Portfolio-Demo-Runbook.md).

## Verified portfolio evidence

- Backend test suite: `118 passed`
- Frontend production build: passing
- GitHub Actions CI: passing
- Live flow: OAuth → repository → Pull Request → diff → Gemini review
- Example live result: risk score `16/100` with two findings
- Public baseline release: [`v0.1.0`](https://github.com/akhilmadhuklkl/ReviewIQ/releases/tag/v0.1.0)

## Repository map

| Area | Location |
| --- | --- |
| React application | [`frontend/`](frontend/) |
| FastAPI application | [`backend/app/`](backend/app/) |
| Local Docker stack | [`docker-compose.portfolio.yml`](docker-compose.portfolio.yml) |
| Product and engineering docs | [`docs/`](docs/) |
| Project tracker | [`ReviewIQ-Project-Plan-Tracker.xlsx`](ReviewIQ-Project-Plan-Tracker.xlsx) |

## License

To be decided before the first public release.
