from app.team_insights import TeamReview, build_team_insights


def test_team_insights_aggregate_reviewers_repositories_and_resolution() -> None:
    report = build_team_insights([
        TeamReview("alice", "acme/demo", 4, 2),
        TeamReview("alice", "acme/other", 2, 2),
        TeamReview("bob", "acme/demo", 1, 0),
    ])
    assert report.review_count == 3
    assert report.resolution_rate == 0.5714
    assert report.by_reviewer["alice"]["resolved_findings"] == 4
    assert report.by_repository["acme/demo"]["findings"] == 5


def test_team_insights_empty_data_is_zeroed() -> None:
    report = build_team_insights([])
    assert report.review_count == 0
    assert report.resolution_rate == 0.0
    assert report.by_repository == {}
