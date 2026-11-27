from .celery_app import celery


@celery.task(bind=True, autoretry_for=(RuntimeError,), retry_backoff=True, retry_kwargs={"max_retries": 3})
def run_review(self, review_id: int) -> dict:
    """Review worker entry point. Agent orchestration is added in MVP1-007."""
    return {"review_id": review_id, "status": "queued-for-analysis", "task_id": self.request.id}

