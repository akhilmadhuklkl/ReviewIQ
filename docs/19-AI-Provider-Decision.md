# AI Provider Decision

## Initial choice

ReviewIQ will start with an OpenAI-compatible provider adapter. The application will keep the provider and model configurable through environment variables.

## Why

- Strong Python integration.
- Structured output support.
- Suitable models for code analysis.
- Easy replacement later through the adapter boundary.

## Constraints

The exact model and API key are intentionally not committed. Select the model after checking current pricing, context limits, privacy requirements, and evaluation results.

