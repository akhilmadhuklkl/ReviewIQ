from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from .tasks import run_review
from .queue_reliability import review_task_id, task_status_payload

router = APIRouter(prefix="/api/v1/reviews", tags=["reviews"])


class ReviewRequest(BaseModel):
    repository: str = Field(min_length=3)
    pull_request_number: int = Field(ge=1)
    diff: str = ""


@router.post("", status_code=202)
def start_review(request: ReviewRequest) -> dict:
    task = run_review.apply_async(
        args=[0, request.diff],
        task_id=review_task_id(request.repository, request.pull_request_number, request.diff),
    )
    return {"status": "queued", "task_id": task.id, "repository": request.repository, "pull_request_number": request.pull_request_number}


@router.get("/{task_id}")
def review_status(task_id: str) -> dict:
    result = run_review.AsyncResult(task_id)
    if result is None or result.status == "PENDING" and not result.id:
        raise HTTPException(status_code=404, detail="Review task not found")
    return task_status_payload(task_id, result.status, result.result if result.ready() else None)
