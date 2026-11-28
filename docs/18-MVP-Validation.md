# ReviewIQ MVP Validation

## Validation date

2026-11-28

## Automated checks

| Area | Command | Result |
| --- | --- | --- |
| Backend tests | `python -m pytest -q -p no:langsmith -p no:asyncio` | 12 passed |
| Backend syntax | `python -m compileall -q backend/app backend/tests` | Passed |
| Frontend production build | `npm run build` from `frontend/` | Passed |
| Docker Compose configuration | `docker compose config --quiet` | Passed |

## MVP workflow covered

1. GitHub OAuth redirects back to the React dashboard.
2. Authorized repositories can be loaded from GitHub.
3. Open pull requests can be selected.
4. Pull request file patches can be loaded as a review diff.
5. Reviews are queued through Redis/Celery.
6. Gemini returns structured review findings.
7. Deterministic risk scoring is applied.
8. The dashboard displays status, score, summary, and findings.

## Remaining live validation

- Complete an end-to-end run with the user’s GitHub OAuth credentials.
- Confirm Redis and PostgreSQL are running through Docker Compose.
- Confirm the configured Gemini key can complete a live review.
- Test a real repository with a small pull request diff.
- Deploy a publicly reachable webhook endpoint before testing GitHub webhook delivery.

## Known limitations

- Review history persistence is not yet complete.
- The dashboard currently requires loading the PR diff before starting a review.
- GitHub review-comment publishing is not enabled.
- Webhook idempotency and production deployment remain follow-up work.
