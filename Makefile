.PHONY: setup test backend frontend build seed reset

setup:
	powershell -ExecutionPolicy Bypass -File scripts/setup.ps1

test:
	powershell -ExecutionPolicy Bypass -File scripts/test.ps1

backend:
	cd backend && python -m uvicorn app.main:app --reload

frontend:
	cd frontend && npm start

build:
	cd frontend && npm run build

seed:
	powershell -ExecutionPolicy Bypass -File scripts/seed.ps1

reset:
	powershell -ExecutionPolicy Bypass -File scripts/reset.ps1
