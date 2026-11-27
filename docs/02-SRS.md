# ReviewIQ — Software Requirements Specification

## Functional requirements
- The system shall authenticate users through GitHub OAuth.
- The system shall list authorized repositories and pull requests.
- The system shall ingest pull-request metadata, changed files, and diffs.
- The system shall start reviews asynchronously and expose status updates.
- The system shall store findings with file, line, severity, evidence, confidence, and recommendation.
- The system shall calculate and display a risk score.
- The system shall retain review history and audit events.
- GitHub comments shall require an explicit product setting or approval workflow.

## Non-functional requirements
- Protect repository content in transit and at rest.
- Keep API operations responsive by using background jobs.
- Make agent failures observable and retryable.
- Return structured, validated AI output.
- Support local development with Docker.
