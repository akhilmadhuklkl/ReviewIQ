import json
import re

from .integrations.gemini import GeminiClient
from .schemas import ReviewSummary
from .risk import apply_deterministic_risk
from .config import settings
from .token_budget import enforce_input_budget


SYSTEM_INSTRUCTION = """You are ReviewIQ, a careful code reviewer. Analyze only the supplied diff. Return valid JSON with this shape: {\"risk_score\": integer 0-100, \"risk_level\": \"Low|Medium|High|Critical\", \"summary\": string, \"findings\": [{\"category\": string, \"severity\": \"low|medium|high|critical\", \"title\": string, \"description\": string, \"file_path\": string, \"start_line\": integer or null, \"end_line\": integer or null, \"evidence\": string, \"recommendation\": string, \"confidence\": number 0-1}]}. Do not invent files, lines, or evidence. If there are no issues, return an empty findings list."""


def build_prompt(diff: str) -> str:
    return f"{SYSTEM_INSTRUCTION}\n\nPULL REQUEST DIFF:\n```diff\n{diff}\n```"


def parse_model_output(text: str) -> ReviewSummary:
    cleaned = text.strip()
    fenced = re.search(r"```(?:json)?\s*(.*?)```", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if fenced:
        cleaned = fenced.group(1).strip()
    return ReviewSummary.model_validate(json.loads(cleaned))


async def review_diff(diff: str) -> ReviewSummary:
    if not diff.strip():
        return ReviewSummary(risk_score=0, risk_level="Low", summary="No code changes were supplied.")
    bounded = enforce_input_budget(diff, settings.llm_max_input_tokens)
    response = await GeminiClient().generate(build_prompt(bounded.text), max_output_tokens=settings.llm_max_output_tokens)
    summary = parse_model_output(response)
    changed_lines = sum(1 for line in diff.splitlines() if line.startswith("+") and not line.startswith("+++"))
    return apply_deterministic_risk(summary, changed_lines)

