import asyncio
from dataclasses import asdict

from .celery_app import celery
from .integrated_review import run_integrated_review


@celery.task(bind=True, autoretry_for=(RuntimeError,), retry_backoff=True, retry_kwargs={"max_retries": 3})
def run_review(self, review_id: int, diff: str = "") -> dict:
    """Run the first Gemini-backed review. Persistence is added with review storage."""
    result = asyncio.run(run_integrated_review(diff))
    return {
        "review_id": review_id,
        "status": "completed",
        "task_id": self.request.id,
        "review": result.summary.model_dump(),
        "specialist_findings": [asdict(finding) for finding in result.specialist_findings],
        "static_findings": [asdict(finding) for finding in result.static_findings],
        "verification": [asdict(verification) for verification in result.verification],
        "metrics": result.metrics.__dict__,
    }

