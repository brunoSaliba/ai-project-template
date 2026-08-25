# Workflow — BUGFIX

1. Diagnose and reproduce the defect.
2. Record expected vs actual behavior and root cause evidence.
3. Assess security sensitivity; upgrade/overlay when relevant.
4. Make a small plan and write scope.
5. Add a failing regression test when feasible.
6. Implement the smallest correct fix.
7. Run relevant tests/checks.
8. Independent code review; security review if required.
9. Retrospective for durable learning when non-trivial.
10. PR for human review/merge.

If fixing the bug requires new product behavior, architecture change or a new trust boundary, upgrade to FEATURE.
