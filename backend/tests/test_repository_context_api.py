import base64

from app.integrations.github import decode_repository_file


def test_decode_repository_file_limits_content() -> None:
    encoded = base64.b64encode(b"guidance" * 20).decode()
    result = decode_repository_file({"path": "AGENTS.md", "content": encoded}, max_chars=10)
    assert result == ("AGENTS.md", "guidancegu")


def test_decode_repository_file_ignores_missing_content() -> None:
    assert decode_repository_file({"path": "README.md"}) is None
