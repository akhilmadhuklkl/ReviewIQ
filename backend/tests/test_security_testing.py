from app.security_testing import run_security_test_matrix, security_test_matrix_passes


def test_security_matrix_covers_core_boundaries() -> None:
    results = run_security_test_matrix()
    names = {result.name for result in results}
    assert {"OAuth state protection", "API token gate", "webhook signature gate", "dependency manifest"} <= names
    assert security_test_matrix_passes(results)
