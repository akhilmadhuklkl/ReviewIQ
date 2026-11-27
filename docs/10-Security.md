# ReviewIQ — Security Architecture

## Controls
- GitHub OAuth and least-privilege GitHub App permissions.
- Encrypt secrets and tokens; never log them.
- Verify webhook signatures and prevent replay attacks.
- Enforce tenant and repository authorization on every request.
- Apply retention limits to source code and diffs.
- Redact secrets before sending context to a model.
- Defend against prompt injection in repository files.
- Rate-limit APIs and protect background workers.
- Maintain audit logs for access and publishing actions.

Security findings are advisory until verified; ReviewIQ must not claim that a repository is secure.
