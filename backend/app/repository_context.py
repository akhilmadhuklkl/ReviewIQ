from dataclasses import dataclass
import hashlib
import json

from .cache import TTLCache
from .config import settings


DEFAULT_CONTEXT_FILES = (
    "AGENTS.md",
    "CONTRIBUTING.md",
    ".github/copilot-instructions.md",
    ".github/review-guidelines.md",
    "README.md",
)

_context_cache: TTLCache["RepositoryContext"] = TTLCache(ttl_seconds=settings.cache_ttl_seconds, max_entries=settings.cache_max_entries)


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
    cache_key = hashlib.sha256(json.dumps({"files": files, "max_chars": max_chars, "context_files": context_files}, sort_keys=True).encode()).hexdigest()
    cached = _context_cache.get(cache_key)
    if cached is not None:
        return cached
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
    result = RepositoryContext(tuple(sources), combined[:max_chars], truncated)
    _context_cache.set(cache_key, result)
    return result


def invalidate_repository_context_cache() -> None:
    _context_cache.invalidate()


def append_context_to_diff(diff: str, context: RepositoryContext) -> str:
    if not context.content:
        return diff
    return f"REPOSITORY GUIDANCE:\n{context.content}\n\nPULL REQUEST DIFF:\n{diff}"
