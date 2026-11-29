from app.repository_context import append_context_to_diff, build_repository_context


def test_context_builder_collects_guidance_files_in_order() -> None:
    context = build_repository_context({"README.md": "README", "AGENTS.md": "Rules"})
    assert context.sources == ("AGENTS.md", "README.md")
    assert context.content.startswith("## AGENTS.md")
    assert "## README.md" in context.content


def test_context_builder_respects_limit() -> None:
    context = build_repository_context({"AGENTS.md": "x" * 100}, max_chars=20)
    assert len(context.content) == 20
    assert context.truncated is True


def test_context_can_be_added_to_review_input() -> None:
    context = build_repository_context({"CONTRIBUTING.md": "Use tests."})
    result = append_context_to_diff("+change", context)
    assert result.startswith("REPOSITORY GUIDANCE:")
    assert "PULL REQUEST DIFF:\n+change" in result
