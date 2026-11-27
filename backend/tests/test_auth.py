from app.auth import sign_state, verify_state
from app.config import settings


def test_oauth_state_round_trip() -> None:
    state = sign_state("test-state")
    assert verify_state(state)
    assert not verify_state(state + "x")
    assert not verify_state(None)


def test_oauth_state_uses_configured_application_secret() -> None:
    original = settings.app_secret_key
    try:
        settings.app_secret_key = "test-secret-one"
        state = sign_state("test-state")
        settings.app_secret_key = "test-secret-two"
        assert not verify_state(state)
    finally:
        settings.app_secret_key = original

