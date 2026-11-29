# MVP 2.2 pilot users and feedback

## Pilot checklist

- Select representative repositories with permission from each pilot participant.
- Confirm GitHub App installation and staging OAuth callback.
- Run one low-risk and one high-risk Pull Request per repository.
- Verify diff loading, review queueing, findings, risk score, evidence, and dashboard rendering.
- Keep GitHub comment publishing in dry-run mode unless the participant explicitly approves a comment.
- Record latency, failures, cost, false positives, missed findings, and usability feedback.
- Triage blocker/high feedback before expanding the pilot.

## Feedback template

```text
Feedback ID:
Repository:
User:
Summary:
Severity: blocker | high | medium | low
Reproduction:
Expected:
Actual:
Status: new | triaged | resolved | wont_fix
```

Pilot exit requires no unresolved blockers, a documented high-severity issue plan, successful review smoke tests, and an explicit pilot release decision.
