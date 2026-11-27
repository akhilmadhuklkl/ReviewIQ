# ReviewIQ — System Architecture

```mermaid
flowchart LR
 U[Developer] --> UI[React Dashboard]
 UI --> API[FastAPI API]
 GH[GitHub] --> WH[Webhook Receiver]
 WH --> Q[Redis/Celery Queue]
 Q --> O[Review Orchestrator]
 O --> A[AI Agents]
 O --> S[Static Analysis]
 A --> DB[(PostgreSQL)]
 S --> DB
 DB --> API
 API --> UI
 O --> GH
```

## Main components
- React + TypeScript frontend: dashboard and review experience.
- FastAPI backend: authentication, APIs, orchestration commands, and authorization.
- Webhook receiver: validates GitHub events and schedules jobs.
- Worker layer: processes reviews outside the request thread.
- Agent workflow: coordinates specialized AI analysis.
- PostgreSQL: users, repositories, reviews, findings, and audit records.
- GitHub App: least-privilege repository access.

## Principle
Use deterministic processing for fetching, parsing, validation, and storage; use AI for interpretation and recommendations.
