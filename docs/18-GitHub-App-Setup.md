# GitHub App and OAuth Setup

## Recommended approach

Use a GitHub App for repository access and webhooks. Use OAuth only for the user sign-in experience if required by the chosen flow.

## Required capabilities

- Read repository metadata.
- Read Pull Requests and changed files.
- Receive Pull Request webhooks.
- Request write access for review comments only when that feature is enabled.

## Security rules

- Use the smallest permissions possible.
- Store client secrets and private keys only in local environment variables or a managed secret store.
- Validate webhook signatures.
- Rotate credentials if they are exposed.
- Never commit `.env`, private keys, or tokens.

The app must be created manually in the GitHub developer settings because it creates account-level credentials.

