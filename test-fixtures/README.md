# ReviewIQ Test Fixtures

Use these fixtures to evaluate the first reviewer before connecting real repositories.

Recommended fixture categories:

- `clean/`: changes that should produce no high-confidence findings.
- `buggy/`: obvious correctness defects.
- `security/`: intentionally vulnerable examples such as unsafe SQL construction.
- `testing/`: changes with missing or weak tests.

Never use real secrets or private production source code in fixtures.

