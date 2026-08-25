# Production Change Workflow Overlay

Use this overlay whenever the planned work includes a production deployment, live migration, production secret rotation, DNS/firewall/IAM change, live infrastructure mutation or a destructive action.

1. Identify the exact production target and blast radius.
2. Confirm the change exists in `external_actions.allowed`.
3. Produce a deployment/change plan including prerequisites, ordering, rollback/roll-forward path and verification.
4. Identify secrets/permissions needed and use least privilege.
5. Complete implementation, tests, verification, code review and required security review before production authorization.
6. Stop at the **Production Gate**. The agent may prepare commands/actions but must not execute the production/destructive side effect.
7. After explicit human approval is recorded, execute only the approved action(s).
8. Verify production health and intended behavior with fresh evidence.
9. Record `production_verification=completed` and promote durable operational knowledge to `.memory-bank/ops/`.
10. If rollback requires a destructive or materially different action not already approved, stop and request a new authorization unless the approved plan explicitly pre-authorized that rollback.

Merge is not production authorization. Production authorization is not permission to merge.
