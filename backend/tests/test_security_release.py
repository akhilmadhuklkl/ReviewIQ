from app.security_release import assess_security_release
from app.security_testing import run_security_test_matrix


def test_security_release_is_go_when_baseline_passes() -> None:
    decision = assess_security_release(run_security_test_matrix())
    assert decision.decision == "go"
    assert decision.blockers == ()
    assert decision.accepted_follow_ups
