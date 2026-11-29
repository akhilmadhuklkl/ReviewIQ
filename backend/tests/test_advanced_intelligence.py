from app.advanced_intelligence import IntelligenceReview, build_repository_insights


def test_repository_insights_detect_recurring_risks() -> None:
    insights = build_repository_insights([
        IntelligenceReview("acme/demo", 80, ("SQL Injection", "Missing tests")),
        IntelligenceReview("acme/demo", 40, (" sql   injection ",)),
        IntelligenceReview("acme/other", 20, ("SQL Injection",)),
    ])
    assert insights[0].average_risk_score == 60.0
    assert insights[0].recurring_risks[0].title == "sql injection"
    assert insights[0].recurring_risks[0].occurrences == 2


def test_repository_insights_can_raise_recurrence_threshold() -> None:
    insights = build_repository_insights([IntelligenceReview("acme/demo", 1, ("Risk",))], minimum_occurrences=2)
    assert insights[0].recurring_risks == ()
