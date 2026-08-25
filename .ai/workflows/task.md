# Workflow — TASK

Use for small, well-bounded changes with low uncertainty.

1. Inspect existing context and define a short design/plan.
2. Assess security risk.
3. Define write scope.
4. Implement.
5. Test changed behavior and regressions.
6. Independent code review appropriate to risk.
7. Update durable documentation if reality changed.
8. PR for human review/merge.

Any High-risk/security-sensitive change is not a normal TASK; upgrade to FEATURE or use security HOTFIX rules.
