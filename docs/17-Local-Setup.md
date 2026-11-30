# Local Setup

## Services

From the repository root, the common Windows workflow is:

```powershell
make setup
make test
make seed
```

The equivalent scripts are in `scripts/`. `reset` removes generated build/test artifacts but preserves Docker volumes and local data.

Start the full local stack from the repository root:

```bash
docker compose up -d
```

This starts the FastAPI backend on `http://localhost:8000`, PostgreSQL, and Redis. For the current portfolio setup, use the strict backend launcher at `scripts/start-backend.ps1`, which reserves the application workflow for port `18001`.

## Backend

For the portfolio workflow, start both services with one command from the repository root:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/start-portfolio.ps1
```

The launcher starts the backend and frontend as separate processes and stops with a clear message if either fixed port is already occupied.

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
powershell -ExecutionPolicy Bypass -File scripts/start-backend.ps1
```

The health endpoint is `http://localhost:18001/health`; readiness is checked at `http://localhost:18001/ready`. The launcher binds the backend to IPv6 loopback (`::1`) because this Windows environment reserves IPv4 port 18001.

## Frontend

```bash
cd frontend
npm install
npm start
```

The dashboard opens at `http://localhost:5174` and checks the backend health endpoint. The frontend is configured with a strict 5174 port and will report a clear error if another process is using it.

## Secrets

Copy `.env.example` to `.env`. Add credentials only to `.env`; never commit that file.

If port 8000 is reserved on your machine, set `API_BASE_URL` to an available backend port in `.env`, set `VITE_API_BASE_URL` in `frontend/.env.local`, and use the same backend callback URL in the GitHub OAuth application settings.

