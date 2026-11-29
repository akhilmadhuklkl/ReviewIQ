from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/demo", tags=["demo"])


@router.post("/review")
def demo_review() -> dict:
    return {
        "repository": "demo/reviewiq-sample",
        "pull_request_number": 42,
        "status": "SUCCESS",
        "result": {"risk_score": 62, "risk_level": "Medium", "summary": "The sample change introduces a security-sensitive input path and should add validation before merging.", "findings": [{"category": "security", "severity": "high", "title": "Validate external input before use", "description": "The demo change passes request data directly into an operation without an explicit validation boundary.", "file_path": "src/demo.py", "start_line": 12, "evidence": "user_input is passed directly to the operation.", "recommendation": "Validate shape, length, and allowed values before use.", "confidence": 0.92}]},
    }
