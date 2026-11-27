from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from .tasks import run_review

router = APIRouter(prefix="/api/v1/reviews", tags=["reviews"])


class ReviewRequest(BaseModel):
    repository_full_name: str = Field(min_length=3)
    pull_request_number: int = Field(ge=1)
    diff: str = ""


@router.post("", status_code=202)
def start_review(request: ReviewRequest) -> dict:
    task = run_review.delay(0, request.diff)
    return {"status": "queued", "task_id": task.id, "repository_full_name": request.repository_full_name, "pull_request_number": request.pull_request_number}


@router.get("/{task_id}")
def review_status(task_id: str) -> dict:
    result = run_review.AsyncResult(task_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Review task not found")
    return {"task_id": task_id, "status": result.status, "result": result.result if result.ready() else None}

