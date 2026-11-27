from fastapi import APIRouter

router = APIRouter(prefix="/api/v1")


@router.get("/reviews")
def list_reviews() -> dict[str, list]:
    """Temporary contract endpoint; replace with database-backed results in MVP1-002."""
    return {"items": []}

