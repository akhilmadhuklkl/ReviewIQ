from app.analytics_release import assess_analytics_release


def test_analytics_release_verifies_core_metrics() -> None:
    release = assess_analytics_release()
    assert release.decision == "go"
    assert "review history filters" in release.verified_metrics
    assert "finding resolution rate" in release.verified_metrics
    assert release.follow_ups
