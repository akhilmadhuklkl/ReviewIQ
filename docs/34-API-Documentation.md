# API Documentation

The canonical API reference is generated from FastAPI at `/docs` (Swagger UI) and `/redoc` (ReDoc). The machine-readable OpenAPI schema is available at `/openapi.json`.

## Authentication

GitHub-backed routes require the `reviewiq_github_token` HttpOnly cookie established by the OAuth callback. Unauthenticated requests return `401`. Invalid request bodies return FastAPI's standard `422` validation response.

## Main contracts

- `POST /api/v1/reviews` queues a review and returns `202` with `task_id`, repository, and pull-request number.
- `GET /api/v1/reviews/{task_id}` returns task state and a safe result payload; an unknown task returns `404`.
- `GET /api/v1/github/...` reads authorized GitHub resources.
- `POST /api/v1/teams` creates an organization; `GET /api/v1/teams` lists the authenticated user's organizations.
- `GET /api/v1/telemetry/summary` returns aggregate token, latency, finding, and grouped cost metrics.

Request examples and response/error schemas are maintained in the generated OpenAPI document and should be updated with every route contract change.
