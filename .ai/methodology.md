# AI Engineering Protocol — Methodology

Turns AI coding into a reproducible process: persistent state, separation of duties, human gates, security throughout. Fast tracks remove ceremony, never security responsibilities.

## Tracks

| Track | Flow |
|---|---|
| HOTFIX | Triage → Containment → Minimal Fix → Tests → Review (+Security if relevant) → PR |
| BUGFIX | Diagnose → Reproduce → Plan → Fix → Tests → Review → PR |
| TASK | Short plan → Implement → Tests → Review → PR |
| FEATURE | Spec → Architecture as needed → Artifact review → **Definition Gate** → Plan → **Plan Gate** → Implement → Test → Verify → Review → Retro → PR |
| EPIC | FEATURE flow + threat model, decomposed plans/gates, staged implementation |
| PROJECT | Discovery → PRD → Spec → Architecture → Threat model → Review → Definition Gate → bootstrap Plan → Plan Gate → scaffold |

Security-sensitive work overlays extra controls and cannot use a quick path. Merge and deploy are separate: production/destructive work needs a Production Gate with target, blast radius, rollback and fresh post-change verification.

## State

One directory per change: `.tasks/<ID>-<slug>/` with `state.json` (authoritative: gates, phase, security, `repo_write_scope`, `external_actions`), plus only the artifacts the track needs (`prd`, `specification`, `architecture`, `threat-model`, `plan`, `verification`, `code-review`, `security-review`, `retrospective`), `session-handoff.md` and `checkpoints/`. Never treat an unapproved gate as approved from chat.

## Human authority

Gates cover decisions on scope, architecture, security posture or write scope. Agents prepare evidence and recommendations; they cannot approve.

## Escalation

If implementation reveals a fact that changes requirements, architecture, security invariants, data model, public contract or write scope: stop, mark blocked, describe the fact, return to the earlier phase, re-review/re-approve if materially affected.

## Evidence hierarchy

1. code/config/tests at current commit; 2. task state and approved artifacts; 3. Memory Bank; 4. authoritative external docs; 5. chat history. Surface conflicts; don't choose silently.

## Capabilities, dependencies, continuity

- Plugins/skills/tools: `.ai/plugin-governance.md`, `.ai/policies/external-actions.md`. Capabilities never govern the methodology.
- Dependency bots: `.ai/dependency-governance.md` (grouped minor/patch, major upgrades manual, never auto-merge, derived from the approved stack).
- Continuity: the repository owns it; new workers follow `.ai/workflows/resume.md`, and a worker change grants no new authority.
