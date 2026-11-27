# AI Provider Decision

## Initial choice

ReviewIQ will start with Google Gemini through Google AI Studio. The application will keep the provider and model configurable through environment variables.

## Why

- A documented free tier is available for development and small projects.
- Gemini models support code-oriented analysis and structured responses.
- The provider can be replaced later through the adapter boundary.

## Constraints

The initial model is `gemini-2.5-flash`. The API key is intentionally not committed. Confirm current quotas, context limits, privacy requirements, and evaluation results before production use.

