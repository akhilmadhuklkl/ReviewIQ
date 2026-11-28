# Local Setup

## Services

Start the full local stack from the repository root:

```bash
docker compose up -d
```

This starts the FastAPI backend on `http://localhost:8000`, PostgreSQL, and Redis.

## Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The health endpoint is `http://localhost:8000/health`; readiness is checked at `http://localhost:8000/ready`.

## Frontend

```bash
cd frontend
npm install
npm start
```

The dashboard opens at `http://localhost:5173` and checks the backend health endpoint.

## Secrets

Copy `.env.example` to `.env`. Add credentials only to `.env`; never commit that file.

If port 8000 is reserved on your machine, set `API_BASE_URL` to an available backend port in `.env`, set `VITE_API_BASE_URL` in `frontend/.env.local`, and use the same backend callback URL in the GitHub OAuth application settings.

