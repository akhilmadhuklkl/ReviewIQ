# Production hardening checklist

Before a production deployment, run the hardening checks and confirm every check passes.

- Use a unique application secret, stored in the deployment secret manager.
- Use a TLS-enabled PostgreSQL connection.
- Configure the GitHub webhook secret and reject invalid signatures.
- Keep CORS restricted to the deployed frontend origin.
- Keep GitHub and AI provider credentials out of source control.
- Run backend tests and frontend builds in CI.
- Back up the database before migrations and retain a tested rollback path.
- Deploy to staging first, then run a smoke test for health, readiness, OAuth, repository listing, diff loading, and review queuing.
- Keep review-comment publishing behind explicit approval and audit logging.
