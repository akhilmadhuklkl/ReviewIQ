# ReviewIQ — Testing Strategy

## Layers
- Unit tests for parsers, scoring, services, and validators.
- API tests for authentication, authorization, pagination, and errors.
- Integration tests with a GitHub sandbox and test database.
- Workflow tests for agent branching, retries, and timeouts.
- End-to-end tests for login through dashboard results.
- AI evaluations using known vulnerable and clean examples.
- Security tests for webhook forgery, tenant isolation, and prompt injection.

Every release should run automated tests in CI and record evaluation results.
