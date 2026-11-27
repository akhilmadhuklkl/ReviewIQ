from app.reviewer import parse_model_output


def test_parse_structured_review() -> None:
    result = parse_model_output('```json\n{"risk_score": 20, "risk_level": "Low", "summary": "Looks good", "findings": []}\n```')
    assert result.risk_score == 20
    assert result.findings == []

