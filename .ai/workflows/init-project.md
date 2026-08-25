# Workflow — INIT PROJECT

Use when starting a new product from this template.

## Phase 0 — Initialize governance

- Create `.tasks/PROJ-000-init/` with `state.json` based on the task template.
- Set track `PROJECT`, phase `discovery`, implementation blocked.
- Inventory all information the human supplied.
- Do not scaffold application code.

## Phase 1 — Discovery

Produce a concise discovery record covering:

- product problem and success outcome;
- users/actors and roles;
- core workflows;
- integrations;
- data types/classification;
- deployment/operational expectations;
- non-functional needs;
- legal/contract/privacy/security constraints explicitly known;
- unknowns that materially affect design.

Avoid interrogating the human for low-value details. Make reasonable, clearly labeled assumptions where they are reversible; escalate decisions that affect scope, security, architecture or cost.

## Phase 2 — Product definition

Product Manager creates:

- `.memory-bank/project/project-charter.md`;
- task `prd.md`.

Include functional and non-functional security requirements from the beginning.

## Phase 3 — Technical specification

Specification Engineer creates `specification.md` with testable behavior, contracts, validation/errors and security acceptance criteria.

## Phase 4 — Architecture + threat model

Architect creates `architecture.md`, relevant ADRs and initial durable system docs.

Security Reviewer creates/validates `threat-model.md` and data classification.

Architecture must cover, as applicable:

- modules/components;
- data storage;
- auth/authz/tenancy;
- integrations;
- background work;
- observability/audit;
- deployment/runtime;
- secrets/configuration;
- CI/CD security strategy;
- backup/restore and failure handling.

## Phase 5 — Independent artifact review

Artifact Reviewer reviews PRD/spec/architecture/threat model. Resolve findings before the gate.

## Human Definition Gate

Present:

- product scope;
- architecture;
- important security invariants;
- major trade-offs;
- data classification;
- risks/unknowns;
- decisions requiring human acceptance.

Stop until explicit human approval is recorded. Application code remains prohibited.

## Phase 6 — Bootstrap implementation plan

Planner creates `plan.md` for repository scaffold and first delivery slices. Define exact `repo_write_scope`.

Plan stack-specific quality/security automation, such as:

- build/test/lint/typecheck;
- dependency vulnerability audit;
- SAST/code scanning appropriate to languages;
- container/IaC scanning if applicable;
- migration checks;
- secret scanning/push protection integration;
- deployment safety checks.

### Dependency management setup

Read `.ai/dependency-governance.md`.

Dependency automation must be derived from the architecture that was approved at the Definition Gate. The generic template configures only GitHub Actions; do not assume `npm`, `pip`, `nuget`, Maven or any other application ecosystem before the architecture establishes it.

The bootstrap plan must state:

- which package ecosystems are actually used by the approved stack;
- which ecosystems will be added to `.github/dependabot.yml`;
- weekly grouped minor/patch version updates by default;
- low simultaneous routine PR limits;
- semver-major version upgrades excluded from routine automated version-update PRs by default;
- security updates remain prioritized and are not silently ignored;
- no dependency auto-merge;
- CI and human review remain mandatory.

Major upgrades discovered later must be handled as explicit `TASK`/`FEATURE` work with impact and migration analysis rather than routine bot maintenance.

## Human Plan Gate

Show planned repository structure, dependencies, workflows, write scope, delivery slices and test/security gates. Stop until explicit approval.

## Phase 7 — Scaffold

Only now create application/source code and stack-specific CI according to the plan.

Configure `.github/dependabot.yml` for the approved stack exactly as authorized in the bootstrap plan. Do not enable application ecosystems that were not approved.

Validate a clean build/test baseline before beginning product features.

## Phase 8 — Feature delivery

Create separate tasks for approved delivery slices and use FEATURE/EPIC workflows. `PROJ-000` closes only after the initial scaffold and project Memory Bank accurately describe the real system.
