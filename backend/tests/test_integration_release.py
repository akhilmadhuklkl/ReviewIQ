from app.integration_release import assess_integration_release


def test_integration_release_is_go_for_github_baseline() -> None:
    release = assess_integration_release()
    assert release.decision == "go"
    assert release.supported_providers == ("github",)
    assert release.blockers == ()
    assert release.follow_ups
