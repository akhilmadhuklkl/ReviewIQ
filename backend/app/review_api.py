from uuid import uuid4

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from .tasks import run_review
from .queue_reliability import review_task_id, task_status_payload

router = APIRouter(prefix="/api/v1/reviews", tags=["reviews"])


class ReviewRequest(BaseModel):
    """Queue a review for one pull-request diff."""
    repository: str = Field(min_length=3)
    pull_request_number: int = Field(ge=1)
    diff: str = ""

    model_config = {"json_schema_extra": {"example": {"repository": "acme/demo", "pull_request_number": 42, "diff": "diff --git a/app.py b/app.py"}}}


class ReviewQueuedResponse(BaseModel):
    status: str = "queued"
    task_id: str
    repository: str
    pull_request_number: int


class ReviewStatusResponse(BaseModel):
    task_id: str
    status: str
    result: dict | None = None


@router.post("", status_code=202, response_model=ReviewQueuedResponse, responses={401: {"description": "GitHub authentication required"}, 422: {"description": "Invalid review request"}})
def start_review(request: ReviewRequest) -> ReviewQueuedResponse:
    task_id = f"{review_task_id(request.repository, request.pull_request_number, request.diff)}-{uuid4().hex[:8]}"
    task = run_review.apply_async(
        args=[0, request.diff],
        task_id=task_id,
    )
    return ReviewQueuedResponse(status="queued", task_id=task.id, repository=request.repository, pull_request_number=request.pull_request_number)


@router.get("/{task_id}", response_model=ReviewStatusResponse, responses={404: {"description": "Review task not found"}})
def review_status(task_id: str) -> ReviewStatusResponse:
    result = run_review.AsyncResult(task_id)
    if result is None or result.status == "PENDING" and not result.id:
        raise HTTPException(status_code=404, detail="Review task not found")
    return ReviewStatusResponse(**task_status_payload(task_id, result.status, result.result if result.ready() else None))
