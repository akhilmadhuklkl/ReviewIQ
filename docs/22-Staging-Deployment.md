# MVP 2.2 staging deployment

## Prepare

1. Copy `.env.staging.example` to `.env.staging`.
2. Replace every placeholder with a deployment secret. Never commit `.env.staging`.
3. Configure the GitHub OAuth callback as `https://api-staging.example.com/auth/github/callback`.
4. Configure the GitHub App webhook URL and secret for the staging API.
5. Point the frontend build variable `VITE_API_BASE_URL` at the staging API.

## Deploy

```bash
docker compose -f docker-compose.staging.yml build
docker compose -f docker-compose.staging.yml up -d
docker compose -f docker-compose.staging.yml exec backend alembic upgrade head
```

Put TLS termination and public routing in front of the backend and frontend with the chosen cloud ingress. Do not expose PostgreSQL or Redis publicly.

## Verify

```bash
curl https://api-staging.example.com/health
curl https://api-staging.example.com/api/v1/status
curl https://api-staging.example.com/ready
docker compose -f docker-compose.staging.yml ps
```

Then complete GitHub OAuth, repository listing, PR diff loading, review queueing, and the MVP 2.1 smoke test against a staging repository.
