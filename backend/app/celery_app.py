from celery import Celery

from .config import settings

celery = Celery("reviewiq", broker=settings.redis_url, backend=settings.redis_url)
celery.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    task_track_started=True,
    timezone="UTC",
    task_acks_late=True,
    task_reject_on_worker_lost=True,
)

