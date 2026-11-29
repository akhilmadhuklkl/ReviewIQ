# MVP 2.2 load and resilience testing

## CI resilience coverage

`backend/tests/test_resilience.py` validates temporary provider recovery, retry exhaustion, and timeout enforcement without network calls.

## Staging load profile

Run against staging only after the environment is configured:

- Start with 5 concurrent review requests for 5 minutes.
- Increase to 20 concurrent requests for 10 minutes.
- Record queue wait time, review latency, failure rate, retry count, token usage, and cost.
- Stop the run if failure rate exceeds 5%, p95 latency exceeds the agreed threshold, or provider quotas are reached.

## Resilience checks

- Provider timeout produces a bounded failure.
- Transient provider failures retry with exponential backoff.
- Permanent failures stop after the configured retry budget.
- Duplicate review requests do not create duplicate persisted results.
- Redis restart and worker restart are tested before pilot acceptance.
