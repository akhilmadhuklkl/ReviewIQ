# ReviewIQ — Product Requirements Document

## Vision
ReviewIQ is a GitHub-connected platform that analyzes pull requests, identifies code-quality and security risks, explains findings, and recommends actions.

## Users
- Individual developers
- Engineering teams
- Technical leads and reviewers

## MVP
GitHub login, repository selection, pull-request ingestion, diff analysis, AI findings, risk score, review history, and a web dashboard.

## Core features
1. Connect GitHub securely.
2. Receive pull-request webhooks.
3. Build review context from diffs and repository metadata.
4. Run deterministic tools and AI agents.
5. Verify important findings.
6. Display findings, severity, confidence, and recommendations.
7. Optionally publish approved comments to GitHub.

## Out of scope for MVP
Billing, enterprise administration, repository-wide RAG, and automatic code changes.

## Success criteria
Reviews are reproducible, findings include evidence, critical findings are verified, and users can understand the result without reading raw model output.
