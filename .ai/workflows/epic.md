# Workflow — EPIC

EPIC is for cross-cutting work and must be decomposed.

1. Product definition and system-level success criteria.
2. Architecture + threat model + migration/compatibility strategy.
3. Independent artifact review.
4. Human Definition Gate.
5. Decompose into independently reviewable FEATURE/TASK slices with explicit dependency order.
6. Define rollout/rollback and observability strategy.
7. Human approval of the staged implementation plan.
8. Execute each child task through its own workflow and PR where practical.
9. Perform epic-level integration/security verification.
10. Retrospective and Memory Bank consolidation.

Avoid a single giant implementation branch whose scope cannot be meaningfully reviewed.
