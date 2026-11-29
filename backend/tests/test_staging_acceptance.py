from app.staging_acceptance import REPRESENTATIVE_ACCEPTANCE_CHECKS, AcceptanceCheck, build_acceptance_report


def test_representative_acceptance_report_passes() -> None:
    report = build_acceptance_report(REPRESENTATIVE_ACCEPTANCE_CHECKS)
    assert report.passed is True
    assert len(report.checks) == 6


def test_acceptance_report_surfaces_defects() -> None:
    report = build_acceptance_report([AcceptanceCheck("review flow", False, "failed", "worker unavailable")])
    assert report.passed is False
    assert report.defects == ("review flow: worker unavailable",)
