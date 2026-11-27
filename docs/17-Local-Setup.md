# Local Setup

## Services

Start PostgreSQL and Redis from the repository root:

```bash
docker compose up -d
```

## Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The health endpoint is `http://localhost:8000/health`.

## Frontend

```bash
cd frontend
npm install
npm start
```

The dashboard opens at `http://localhost:5173` and checks the backend health endpoint.

## Secrets

Copy `.env.example` to `.env`. Add credentials only to `.env`; never commit that file.

