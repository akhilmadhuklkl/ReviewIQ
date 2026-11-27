from pydantic import BaseModel, Field


class Finding(BaseModel):
    category: str
    severity: str
    title: str
    description: str
    file_path: str
    start_line: int | None = Field(default=None, ge=1)
    end_line: int | None = Field(default=None, ge=1)
    evidence: str
    recommendation: str
    confidence: float = Field(ge=0, le=1)


class ReviewSummary(BaseModel):
    risk_score: int = Field(ge=0, le=100)
    risk_level: str
    summary: str
    findings: list[Finding] = []

