from celery import Celery

from .config import settings

celery = Celery("reviewiq", broker=settings.redis_url, backend=settings.redis_url, include=["app.tasks"])
celery.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    task_track_started=True,
    timezone="UTC",
    task_acks_late=True,
    task_reject_on_worker_lost=True,
    worker_prefetch_multiplier=1,
    task_default_queue="reviews",
    task_time_limit=900,
    task_soft_time_limit=840,
    result_expires=86400,
    broker_transport_options={"visibility_timeout": 3600},
)

