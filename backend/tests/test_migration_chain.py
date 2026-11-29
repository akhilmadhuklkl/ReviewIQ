import importlib.util
from pathlib import Path


def load_revision(filename: str):
    path = Path(__file__).parents[1] / "migrations" / "versions" / filename
    spec = importlib.util.spec_from_file_location(filename, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_review_pipeline_migration_precedes_team_migration() -> None:
    review = load_revision("002_review_pipeline_results.py")
    team = load_revision("003_team_persistence.py")
    assert review.revision == "002_review_pipeline_results"
    assert team.down_revision == review.revision
