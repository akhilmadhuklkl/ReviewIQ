# ReviewIQ — AI & LLM Engineering Specification

## Model strategy
Use a provider-independent adapter so models can be changed without rewriting business logic. Select models by quality, latency, context window, privacy, and cost.

## Context engineering
Provide the relevant diff, surrounding code, language, repository instructions, test files, and static-analysis evidence. Do not send an entire repository by default.

## Output contract
Require JSON validated by Pydantic. Reject malformed output and retry with a correction prompt. Every claim must cite a file and line range when possible.

## Reliability controls
- Separate detection from verification.
- Prefer evidence-backed findings.
- Use confidence thresholds.
- Never treat model output as proof without validation.
- Maintain an evaluation dataset of known bugs and clean pull requests.

## Future RAG
Index repository documentation and coding standards with pgvector only after the MVP is reliable.
