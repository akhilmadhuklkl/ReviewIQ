import asyncio

from .celery_app import celery
from .reviewer import review_diff


@celery.task(bind=True, autoretry_for=(RuntimeError,), retry_backoff=True, retry_kwargs={"max_retries": 3})
def run_review(self, review_id: int, diff: str = "") -> dict:
    """Run the first Gemini-backed review. Persistence is added with review storage."""
    result = asyncio.run(review_diff(diff))
    return {"review_id": review_id, "status": "completed", "task_id": self.request.id, "review": result.model_dump()}

