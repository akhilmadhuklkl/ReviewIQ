from app.threat_model import THREATS, threat_model_ready


def test_threat_model_covers_required_assets_and_boundaries() -> None:
    assets = {threat.asset for threat in THREATS}
    assert {"GitHub access token", "Private repository source", "Repository instructions", "Review comments"} <= assets
    assert threat_model_ready()


def test_each_threat_has_controls_and_residual_risk() -> None:
    assert all(threat.controls and threat.residual_risk for threat in THREATS)
