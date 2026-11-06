# Testing Policy

Testing depth follows risk, not file count.

## Cost discipline

Batch edits, then test. Iterate on the affected test/file; run the full suite, typecheck and build once before completion. Truncate output; do not re-run a failing test without a new hypothesis.

## Minimum expectations

- BUGFIX: reproduce the defect, then add a regression test.
- TASK: test changed behavior and nearby regression risk.
- FEATURE: unit + integration tests for primary rules; end-to-end where the user journey or integration boundary warrants it.
- EPIC/PROJECT: test strategy is part of architecture and implementation planning.

## Security-sensitive expectations

Add negative tests that try to violate security invariants, including as applicable:

- unauthenticated access;
- wrong role/permission;
- cross-tenant/cross-object access;
- tampered identifiers or claims;
- invalid/malicious file/input boundaries;
- replayed/invalid webhook signatures;
- external dependency timeout/error behavior;
- rate/size/resource limits;
- sensitive data not appearing in logs/errors.

Passing tests are necessary evidence, not proof of security.
