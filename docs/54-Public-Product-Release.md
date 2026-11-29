# ReviewIQ Public Product Release

## Current decision

**NO-GO pending production launch evidence.**

The public release package is prepared, but the release must remain gated until staging acceptance, production monitoring, on-call/support ownership, and rollback verification are recorded. This preserves the MVP 2.9 launch hold rather than implying that local tests alone authorize production launch.

## Customer getting started

1. Authorize the ReviewIQ GitHub App/OAuth integration with the least privilege required.
2. Select an authorized repository and pull request.
3. Load the pull-request diff and run the AI review.
4. Inspect the risk score, evidence, recommendations, specialist findings, and verification status.
5. Treat findings as advisory and require human approval before publishing comments.

## Support process

- P1: suspected data exposure or service-wide outage; page the on-call lead and engineering owner.
- P2: queue backlog, provider outage, or repeated review failures; page the on-call engineer.
- P3: individual review issue or usage question; route to the support queue.
- Never include tokens, secrets, or private source in support tickets.

## Launch checklist

- [ ] Staging acceptance signed off with representative repositories.
- [ ] Health, readiness, queue, provider, cost, and error-rate alerts verified.
- [ ] On-call owner and support escalation path named.
- [ ] Rollback and data recovery verified.
- [ ] Customer docs, privacy/retention policy, and change log published.

## Changelog

### v0.1 baseline

- GitHub-connected AI pull-request reviews.
- Deterministic static analysis, specialist findings, verification, and risk scoring.
- Queue reliability, cost controls, security baseline, analytics foundations, and enterprise workspace foundations.

## Public roadmap

- Complete staging evidence and production launch gates.
- Persist organization policies, billing, audit, and analytics endpoints.
- Add authenticated GitLab/Bitbucket providers and real notification adapters.
- Add browser component/axe testing and broader customer administration.
