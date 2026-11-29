from app.go_live import GoLiveEvidence, make_go_live_decision


def test_go_live_is_no_go_until_environment_evidence_exists() -> None:
    decision = make_go_live_decision(GoLiveEvidence(False, False, False, False))
    assert decision.decision == "no-go"
    assert len(decision.blockers) == 4
    assert decision.launch_gates


def test_go_live_is_go_when_all_gates_pass() -> None:
    decision = make_go_live_decision(GoLiveEvidence(True, True, True, True))
    assert decision.decision == "go"
    assert decision.blockers == ()
