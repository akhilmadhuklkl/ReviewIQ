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

## Pull requests

- Keep changes small and focused.
- Update documentation when behavior or architecture changes.
- Add tests for new behavior.
- Do not commit secrets, tokens, `.env` files, or private repository content.
- Explain validation steps and known limitations in the PR description.

## MVP acceptance test

A user can authenticate with GitHub, choose an authorized repository and Pull Request, start a review, and view evidence-backed findings with a risk score in the dashboard.

