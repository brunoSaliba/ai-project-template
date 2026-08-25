# Workflow — INIT EXISTING PROJECT

Use when adopting the protocol in an existing codebase.

## Read-only discovery first

Do not change product behavior during adoption.

Inventory:

- repository structure and languages;
- runtime/deployment topology;
- data stores/migrations;
- authentication/authorization/tenancy;
- external integrations;
- sensitive data and secrets/config strategy;
- CI/CD and branch protections that are visible;
- tests and quality tooling;
- dependency/supply-chain approach;
- logging/monitoring/backup/rollback documentation;
- known technical/security debt supported by evidence.

## Build Memory Bank

Create/update:

- `.memory-bank/project/project-charter.md`;
- `.memory-bank/system/architecture.md`;
- `.memory-bank/system/data-and-security.md`;
- `.memory-bank/system/integrations.md`;
- `.memory-bank/ops/deployment.md`;
- root `SECURITY.md` with real boundaries/invariants.

## Threat model

Identify assets, actors, trust boundaries, important entry points and security invariants. Do not claim controls exist merely because documentation says so; distinguish observed implementation from intent.

## Review and checkpoint

Present current architecture, security posture, confidence/unknowns and recommended protocol adoption changes. Governance-file adoption may proceed as approved; unrelated refactoring becomes separate tasks.
