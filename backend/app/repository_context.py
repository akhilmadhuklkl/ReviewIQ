from dataclasses import dataclass


DEFAULT_CONTEXT_FILES = (
    "AGENTS.md",
    "CONTRIBUTING.md",
    ".github/copilot-instructions.md",
    ".github/review-guidelines.md",
    "README.md",
)


@dataclass(frozen=True)
class RepositoryContext:
    sources: tuple[str, ...]
    content: str
    truncated: bool


def build_repository_context(
    files: dict[str, str],
    *,
    max_chars: int = 12000,
    context_files: tuple[str, ...] = DEFAULT_CONTEXT_FILES,
) -> RepositoryContext:
    sections: list[str] = []
    sources: list[str] = []
    for path in context_files:
        content = files.get(path, "").strip()
        if not content:
            continue
        sections.append(f"## {path}\n{content}")
        sources.append(path)
    combined = "\n\n".join(sections)
    truncated = len(combined) > max_chars
    return RepositoryContext(tuple(sources), combined[:max_chars], truncated)


def append_context_to_diff(diff: str, context: RepositoryContext) -> str:
    if not context.content:
        return diff
    return f"REPOSITORY GUIDANCE:\n{context.content}\n\nPULL REQUEST DIFF:\n{diff}"
