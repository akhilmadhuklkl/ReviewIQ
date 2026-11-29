from app.public_release import PublicReleaseGate, build_public_release_plan


def test_public_release_stays_no_go_until_launch_gates_pass() -> None:
    plan = build_public_release_plan([PublicReleaseGate("staging sign-off", False, "pending")])
    assert plan.decision == "no-go"
    assert plan.blockers == ("staging sign-off",)


def test_public_release_goes_when_all_gates_pass() -> None:
    plan = build_public_release_plan([PublicReleaseGate("docs", True, "published"), PublicReleaseGate("support", True, "ready")])
    assert plan.decision == "go"
