# ReviewIQ — Database Design

## Core entities
- `users`: identity and GitHub account reference.
- `organizations`: team ownership and settings.
- `repositories`: GitHub repository metadata.
- `pull_requests`: PR number, branch, commit, and status.
- `reviews`: execution status, score, duration, and model metadata.
- `findings`: category, severity, confidence, evidence, file, and lines.
- `agent_runs`: agent status, tokens, latency, and errors.
- `audit_events`: security and administrative history.

## Rules
Use UUID primary keys, timestamps, foreign keys, indexes on repository and PR identifiers, and encrypted storage for tokens. Retain raw code only as long as the privacy policy permits.
