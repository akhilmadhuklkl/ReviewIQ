# ReviewIQ Portfolio Demo Runbook

## Start the application

From the repository root:

```powershell
docker compose up -d postgres redis
powershell -ExecutionPolicy Bypass -File scripts/start-portfolio.ps1
```

The first command starts the local PostgreSQL and Redis dependencies. The launcher then starts the backend on port `18001`, the Celery review worker, and the frontend on port `5174`. It removes stale ReviewIQ processes when they can be identified safely and reports unrelated port conflicts.

## Demo mode

Open:

```text
http://localhost:5174/?demo=1
```

Demo mode uses a local sample pull request and does not require GitHub or AI credentials. A successful demo shows a risk score of `62/100` and one representative security finding.

## GitHub-connected mode

1. Open `http://localhost:5174`.
2. Select **Connect GitHub**.
3. Authorize the configured ReviewIQ OAuth application.
4. Return to the dashboard and select **Load repositories**.
5. Choose a repository and pull request.
6. Load the diff and run the review.

The OAuth callback must return to the frontend URL configured in the local `.env`. The local frontend is fixed to port `5174`.

## Troubleshooting

- If port `18001` is occupied by an unrelated process, stop that process or choose an approved backend port and update the frontend API target consistently.
- If port `5174` is occupied by an unrelated process, stop it before starting the launcher.
- If the page says **Backend unavailable**, verify `http://localhost:18001/health` before refreshing the frontend.
- If a review remains **Queueing**, verify Redis is running with `docker compose ps` and check the worker log at `backend/reviewiq-worker.err.log`.
- If GitHub redirects to an error page, verify the OAuth callback URL, client ID, and frontend URL agree.
- Never commit `.env`, OAuth secrets, access tokens, or provider API keys.

## Stop local services

Stop only the ReviewIQ processes started for this session. Confirm the process command line before stopping any process that owns port `18001` or `5174`.
