# Contributing to ReviewIQ

## Branches

Use `main` for stable code. Create focused feature branches:

```text
feature/project-setup
feature/github-auth
feature/pr-ingestion
feature/ai-reviewer
feature/dashboard
```

## First-time onboarding

1. Fork or clone the repository and create a focused `feature/` branch.
2. Copy `.env.example` to `.env`; never commit the resulting file.
3. Run `make setup` from the repository root.
4. Start dependencies with `docker compose up -d`.
5. Run `make test` before opening a pull request.
6. Use `make backend` and `make frontend` in separate terminals for local development.

On Windows, the Makefile delegates to the PowerShell scripts in `scripts/`. Read [`docs/17-Local-Setup.md`](docs/17-Local-Setup.md) for environment and port details.

## Pull requests

- Keep changes small and focused.
- Update documentation when behavior or architecture changes.
- Add tests for new behavior.
- Do not commit secrets, tokens, `.env` files, or private repository content.
- Explain validation steps and known limitations in the PR description.
- Keep API examples, tracker status, and relevant docs synchronized with behavior changes.

## Pull-request checklist

- [ ] Tests and frontend build pass.
- [ ] No secrets, tokens, `.env` files, or private source were added.
- [ ] Security and data-retention impact was considered.
- [ ] Documentation and tracker were updated when applicable.
- [ ] Known limitations and rollback considerations are stated.

## MVP acceptance test

A user can authenticate with GitHub, choose an authorized repository and Pull Request, start a review, and view evidence-backed findings with a risk score in the dashboard.

