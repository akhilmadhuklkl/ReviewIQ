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

This starts the FastAPI backend on `http://localhost:8000`, PostgreSQL, and Redis. For the current portfolio setup, use backend port `18001` when running the API manually.

## Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 18001 --reload
```

The health endpoint is `http://localhost:18001/health`; readiness is checked at `http://localhost:18001/ready`.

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

