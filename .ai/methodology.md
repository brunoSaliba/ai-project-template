# AI Engineering Protocol

## Objective

Turn AI coding from an unconstrained conversation into a reproducible engineering process with persistent state, separation of duties, human decision gates and security throughout the lifecycle.

## Lifecycle

For a full project or feature:

1. Discovery
2. Product definition
3. Technical specification
4. Architecture and threat modeling
5. Independent artifact review
6. Human Definition Gate
7. Implementation planning and write-scope definition
8. Human Plan Gate
9. Implementation
10. Automated and adversarial testing
11. Specification verification
12. Code review
13. Security review when applicable
14. Retrospective and Memory Bank promotion
15. Pull request
16. CI / security gates
17. Human review and merge
18. Production Gate when live/destructive side effects are planned
19. Production execution and fresh production verification

Fast tracks intentionally remove unnecessary ceremony, never security responsibilities.

## State model

Each change gets one directory under `.tasks/`, for example:

```text
.tasks/FEAT-003-soc-integration/
  state.json
  prd.md
  specification.md
  threat-model.md
  architecture.md
  plan.md
  test-plan.md
  verification.md
  code-review.md
  security-review.md
  retrospective.md
```

`state.json` is authoritative for machine-readable task state. The AI must not reinterpret an unapproved gate as approved based on chat context.

## Track matrix

| Track | Normal flow |
|---|---|
| HOTFIX | Triage -> Containment -> Minimal Fix -> Tests -> Review -> Security Review if relevant -> PR |
| BUGFIX | Diagnose -> Reproduction -> Plan -> Fix -> Tests -> Review -> Retro -> PR |
| TASK | Short Design/Plan -> Implement -> Tests -> Review -> Retro -> PR |
| FEATURE | Product/Spec -> Architecture as needed -> Review -> Definition Gate -> Plan -> Plan Gate -> Implement -> Test -> Verify -> Review -> Retro -> PR |
| EPIC | Product -> Spec -> Architecture -> Threat Model -> Review -> Definition Gate -> decomposed Plans -> Plan Gates -> staged implementation -> Verify -> Review -> Retro -> PRs |
| PROJECT | Discovery -> PRD -> Spec -> Architecture -> Threat Model -> Review -> Definition Gate -> bootstrap Plan -> Plan Gate -> scaffold -> staged features |

Security-sensitive work overlays extra controls and cannot silently use the quick path.

## Human authority

Human gates exist for decisions that materially affect product scope, architecture, security posture or implementation scope. Agents may prepare recommendations and evidence but cannot approve themselves.

## Escalation rule

When implementation discovers an assumption that changes requirements, architecture, security invariants, data model, public contract or write scope:

1. stop;
2. mark the task blocked;
3. describe the new fact;
4. return to the appropriate earlier phase;
5. re-review and re-approve if the prior decision is materially affected.

## Evidence hierarchy

Prefer evidence in this order:

1. repository code/configuration/tests at the current commit;
2. task state and approved artifacts;
3. Memory Bank documents;
4. authoritative external documentation;
5. chat history / agent narrative.

If sources conflict, surface the conflict rather than choosing silently.

## Plugins, skills and external actions

The methodology governs capabilities; capabilities do not govern the methodology. See `.ai/plugin-governance.md` and `.ai/policies/external-actions.md`.

A task records both repository write scope and external side-effect scope. The Plan Gate freezes both. Tool/plugin evidence must be independently verified before it can satisfy verification or review requirements.

## Dependency automation

Dependency bots are maintenance capabilities, not an alternate delivery workflow. Read `.ai/dependency-governance.md`.

Rules:

- enable package ecosystems only after they are part of the approved project architecture;
- the generic template configures only GitHub Actions;
- routine minor/patch updates should be grouped and rate-limited to avoid PR floods;
- semver-major version upgrades are manual `TASK`/`FEATURE` work by default, with impact/migration analysis and normal verification;
- security updates remain prioritized and must not be silently ignored merely because routine major version PRs are disabled;
- dependency PRs never auto-merge and still require CI plus human review.

During `INIT PROJECT`, dependency-management configuration is derived from the approved stack and included explicitly in the bootstrap implementation plan before the Plan Gate.

## Production boundary

Merge and deployment are separate decisions. A task that includes `PRODUCTION_CHANGE` or `DESTRUCTIVE` actions requires a Production Gate before execution. The production plan must state target, blast radius, rollback/roll-forward and verification. After execution, production verification must use fresh evidence.

## Cross-AI continuity

The repository, not the current model conversation, owns task continuity.

Each task contains:

```text
.tasks/FEAT-007-example/
  state.json
  session-handoff.md
  checkpoints/
    001-checkpoint.json
    002-checkpoint.json
  ...approved artifacts...
```

`state.json` remains authoritative for gates, phase, security classification, write scope and external actions. `session-handoff.md` is the latest human-readable baton pass. Checkpoints are immutable evidence snapshots of workflow state plus Git branch/HEAD/working tree at meaningful boundaries.

A new AI worker follows `.ai/workflows/resume.md` before modifying code. If the prior session died without a handoff, live Git state is compared to the latest checkpoint and all later work is treated as unverified until inspected. Changing workers never resets approvals or gives permission to reinterpret approved scope.
