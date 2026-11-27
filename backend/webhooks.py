from fastapi import APIRouter, Header, HTTPException, Request

from .ingestion import parse_pull_request_event, verify_signature

router = APIRouter(prefix="/api/v1/webhooks", tags=["webhooks"])


@router.post("/github")
async def github_webhook(request: Request, x_github_event: str | None = Header(default=None), x_hub_signature_256: str | None = Header(default=None)) -> dict:
    body = await request.body()
    if not verify_signature(body, x_hub_signature_256):
        raise HTTPException(status_code=401, detail="Invalid webhook signature")
    if x_github_event != "pull_request":
        return {"status": "ignored", "event": x_github_event}
    event = parse_pull_request_event(body)
    if not event["repository_full_name"] or not event["pull_request_number"]:
        raise HTTPException(status_code=400, detail="Incomplete Pull Request event")
    return {"status": "accepted", "event": event}

