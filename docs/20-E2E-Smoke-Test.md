# MVP 2.1 end-to-end smoke test

The automated smoke test uses `backend/tests/fixtures/sample_pr.diff` and validates the integrated review path without calling external providers:

1. Repository guidance is added to the review input.
2. The AI response is parsed into the structured review schema.
3. Specialist agents inspect security, quality, and test coverage signals.
4. Static-analysis adapters inspect Python and JavaScript/TypeScript changes.
5. High-severity findings are verified.
6. Deterministic risk scoring is applied.
7. Review metrics are recorded and serialized.

Run it with:

```bash
python -m pytest -q -p no:langsmith -p no:asyncio backend/tests/test_review_pipeline_e2e.py
```
