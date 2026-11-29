# ReviewIQ portfolio release

## One-line description

ReviewIQ turns a GitHub Pull Request diff into an evidence-backed risk review using deterministic checks, specialist agents, verification, and optional approved comment publishing.

## Architecture overview

```mermaid
flowchart LR
  UI[React dashboard] --> API[FastAPI API]
  API --> GH[GitHub OAuth and PR APIs]
  API --> Q[Redis/Celery queue]
  Q --> REVIEW[Review pipeline]
  REVIEW --> AI[Gemini structured reviewer]
  REVIEW --> SPECIALISTS[Security, quality, coverage agents]
  REVIEW --> STATIC[Python and JS/TS static adapters]
  REVIEW --> VERIFY[Finding verifier]
  VERIFY --> RISK[Risk scoring]
  RISK --> UI
  VERIFY -. approved only .-> COMMENTS[GitHub review comments]
```

## Demonstration flow

1. Start the backend and frontend locally.
2. Select **Connect GitHub** and authorize the ReviewIQ GitHub App.
3. Choose an authorized repository and open Pull Request.
4. Load the Pull Request diff.
5. Run the AI review.
6. Inspect risk score, findings, evidence, recommendations, and specialist results.
7. Keep comment publishing in dry-run mode unless an explicit approval is given.

## Case study

ReviewIQ addresses the gap between raw CI output and a developer-ready review. It combines deterministic rules for repeatable signals with AI for explanation and prioritization. High-severity findings receive a verification step, while risk scoring gives reviewers a compact decision signal. The current MVP is intentionally transparent: every finding carries evidence and a recommendation, and outbound GitHub comments are approval-gated.

## Current limitations

- Persistent telemetry dashboards are not yet deployed.
- Team roles are a domain foundation and still need database/API integration.
- Repository context currently accepts fetched file content; automatic GitHub context retrieval is a follow-up.
- Production staging, load testing, backup validation, and rollback drills remain environment-specific.
