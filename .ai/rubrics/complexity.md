# Complexity Rubric

Score complexity before choosing the workflow. Use the highest reasonable score when uncertain.

Add points for each material factor:

- +1: multiple files or modules
- +1: public API/contract behavior changes
- +1: database/schema migration
- +1: external integration
- +1: async/background processing
- +1: infrastructure/deployment change
- +1: cross-cutting architecture impact
- +1: backward compatibility/data migration concerns
- +1: security-sensitive trust-boundary impact
- +1: multiple user roles/tenants or complex business rules

Guidance:

- 0–1: trivial/small TASK
- 2–3: TASK or BUGFIX
- 4–6: FEATURE
- 7+: EPIC

Security sensitivity can force a minimum FEATURE workflow even at low implementation complexity.
