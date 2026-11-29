from fastapi import APIRouter, Header, HTTPException, Request

from .ingestion import parse_pull_request_event, verify_signature
from .tasks import run_review
from .webhook_automation import DeliveryRegistry, webhook_task_id

router = APIRouter(prefix="/api/v1/webhooks", tags=["webhooks"])
delivery_registry = DeliveryRegistry()


@router.post("/github")
async def github_webhook(request: Request, x_github_event: str | None = Header(default=None), x_github_delivery: str | None = Header(default=None), x_hub_signature_256: str | None = Header(default=None)) -> dict:
    body = await request.body()
    if not verify_signature(body, x_hub_signature_256):
        raise HTTPException(status_code=401, detail="Invalid webhook signature")
    if x_github_event != "pull_request":
        return {"status": "ignored", "event": x_github_event}
    event = parse_pull_request_event(body)
    if not event["repository_full_name"] or not event["pull_request_number"]:
        raise HTTPException(status_code=400, detail="Incomplete Pull Request event")
    delivery_id = x_github_delivery or str(event.get("delivery_id") or "unknown")
    if not delivery_registry.claim(delivery_id):
        return {"status": "duplicate", "delivery_id": delivery_id}
    if event["action"] not in {"opened", "reopened", "synchronize"}:
        return {"status": "ignored", "event": event}
    task = run_review.apply_async(args=[0, ""], task_id=webhook_task_id(delivery_id, event["repository_full_name"], event["pull_request_number"]))
    return {"status": "accepted", "delivery_id": delivery_id, "task_id": task.id, "event": event}
