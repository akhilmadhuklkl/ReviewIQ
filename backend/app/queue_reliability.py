import hashlib
from typing import Any


def review_task_id(repository: str, pull_request_number: int, diff: str) -> str:
    """Return a stable task id so duplicate submissions reuse one queue identity."""
    payload = f"{repository.strip().lower()}:{pull_request_number}:{diff}".encode()
    return "review-" + hashlib.sha256(payload).hexdigest()[:32]


def task_status_payload(task_id: str, status: str, result: Any = None) -> dict:
    """Expose task results without leaking exception details or internal objects."""
    payload = {"task_id": task_id, "status": status}
    if status == "SUCCESS":
        payload["result"] = result
    elif status == "FAILURE":
        payload["result"] = {"status": "failed", "message": "Review task failed; retry or inspect worker logs."}
    else:
        payload["result"] = None
    return payload
