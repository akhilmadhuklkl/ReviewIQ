from app.auth import sign_state, verify_state


def test_oauth_state_round_trip() -> None:
    state = sign_state("test-state")
    assert verify_state(state)
    assert not verify_state(state + "x")
    assert not verify_state(None)

