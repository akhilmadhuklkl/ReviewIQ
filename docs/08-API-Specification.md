# ReviewIQ — API Specification

## Endpoints
```text
GET  /health
GET  /me
GET  /repositories
GET  /repositories/{id}/pull-requests
POST /pull-requests/{id}/reviews
GET  /reviews/{id}
GET  /reviews/{id}/findings
POST /webhooks/github
POST /reviews/{id}/publish-comments
```

## API rules
Use versioned JSON APIs, OAuth/session authentication, pagination, consistent error envelopes, request IDs, and idempotent webhook processing. Validate GitHub webhook signatures before accepting events.
