# ReviewIQ — Agentic AI Architecture

## Agents
- **Code Quality Agent:** bugs, smells, complexity, maintainability.
- **Security Agent:** secrets, injection, authorization, unsafe handling.
- **Test Analysis Agent:** missing tests, weak assertions, coverage gaps.
- **Verification Agent:** checks evidence and reduces false positives.
- **Summary Agent:** produces a clear review summary and next steps.

## Workflow
```mermaid
flowchart TD
 I[Ingest PR] --> C[Build Context]
 C --> P[Parallel Specialist Agents]
 P --> V[Verify High-Risk Findings]
 V --> R[Calculate Risk]
 R --> S[Generate Summary]
 S --> O[Show or Publish Results]
```

Agents share a typed workflow state. Each finding must contain evidence, location, severity, confidence, and recommendation. Budget limits, retries, timeouts, and fallback behavior are mandatory.
