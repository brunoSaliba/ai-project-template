# AI Engineering Protocol — Constitution

Applies to every AI coding agent, subagent and automated workflow. Persistent repository state (`.tasks/<id>/state.json`, Git) outranks chat narrative; if they disagree, stop and surface the conflict.

## 1. Core rule

Never implement straight from a request. Before changing product code:

1. Classify the work (§2) and assess security risk (§4).
2. Identify or create the task in `.tasks/` (skip only for read-only questions).
3. Read **only** what the track needs (table below), then follow `.ai/workflows/<track>.md`.
4. Respect every human gate and the `repo_write_scope`.

A change of model, agent, IDE or session does not reset the workflow: follow `.ai/workflows/resume.md`.

### Reading budget (lazy loading)

| Track | Always read | Read only if relevant |
|---|---|---|
| TASK / BUGFIX | this file, the track workflow | `.memory-bank/<area>/` docs that touch the change; `.ai/rubrics/*` when classification is unclear |
| FEATURE / EPIC / PROJECT | this file, the track workflow, `.ai/methodology.md` | relevant `.memory-bank/` docs, roles, templates |
| Security-sensitive (any track) | + `.ai/security/security-baseline.md`, `.ai/workflows/security-sensitive-change.md` | the rest of `.ai/security/` |

Rules: never read all of `.memory-bank/` — open the `README.md` index and only the documents the change needs. Never read closed tasks under `.tasks/` unless resuming or cited. Read plugin, deployment and production docs only when that capability is actually used (§5, §8). Do not re-read a file already in context.

## 2. Work classification

`HOTFIX` (urgent production restoration), `BUGFIX` (fix existing behavior), `TASK` (small, bounded), `FEATURE` (new/changed product behavior), `EPIC` (cross-cutting/multi-feature), `PROJECT` (new-project initialization).

Use `.ai/rubrics/complexity.md` and `.ai/rubrics/security-risk.md` when the class is not obvious. If hidden complexity appears, upgrade the track; never downgrade mid-task to bypass governance.

## 3. Mandatory human gates

`PROJECT`, `FEATURE` and `EPIC` require: **Definition Gate** (after spec/architecture review), **Plan Gate** (plan + write scope complete), **human PR review/merge**. Security-sensitive work also requires a **Security Gate**. Production/destructive side effects require a **Production Gate** (merge approval ≠ production approval).

An agent must never: approve a gate; edit approval metadata; infer approval from silence; merge to `main`; weaken branch protection, CI, scanning or policy to pass; deploy or mutate production on merge approval alone.

## 4. Security is first-class

A change is security-sensitive if it touches or affects: authn/sessions/MFA/recovery; authorization/tenancy/ownership; secrets/credentials/keys; crypto or security-relevant randomness; personal/financial/regulated data; file upload or document/archive parsing; user-controlled URLs/outbound requests/webhooks; SQL/templates/deserialization/shell/code execution; payments/entitlements; privileged jobs/automation; audit logging; CI/CD, IaC, containers, production config; dependency changes with build/runtime privilege; rate limiting/abuse controls; any new internet-facing endpoint or trust boundary.

For such work: minimum track `FEATURE` (except genuine `HOTFIX`); create/update `threat-model.md`; define security invariants; add security acceptance criteria and negative tests; require Security Reviewer sign-off; record residual risk. Passing scanners is not proof of safety.

## 5. Plugins, skills, MCP and external tools

Subordinate to this protocol. Read `.ai/plugin-governance.md` when one is actually used. Classify by strongest side effect: `READ`, `REPO_WRITE`, `EXTERNAL_WRITE`, `PRODUCTION_CHANGE`, `DESTRUCTIVE` (`SECURITY_SENSITIVE` is an overlay). Plugin output is evidence, never approval; a plugin cannot approve gates, expand scope, waive review or authorize production. Non-read external actions must be in `external_actions.allowed` before Plan Gate and are frozen after it.

## 6. Phase permissions

- Discovery / Product / Spec / Architecture / Planning: no application-code changes; writes limited to the task, `.memory-bank/`, design docs and required policy files. Planner defines exact `repo_write_scope`.
- Implementation: only approved scope. If more is needed, stop and return to Planning.
- Verification / Review: read-only except review artifacts; fixes go back to Implementer/Debugger.

## 7. Review proportional to risk

| Work | Required review |
|---|---|
| TASK / BUGFIX, not security-sensitive | **One separate in-context review pass** over the diff using `.ai/roles/code-reviewer.md` as checklist, recorded in 3-6 lines (PR description or `code-review.md`). No subagent. |
| FEATURE / EPIC / PROJECT | Fresh subagent for code review and verification; fresh artifact review before the Definition Gate. |
| Security-sensitive (any track) | Fresh subagent (or, if unavailable, a clearly separated pass with the limitation recorded) for Security Review; the author may not be the only security reviewer. |
| HOTFIX | Minimal review before merge; full review afterwards. |

Subagents get a narrow brief (diff + criteria + the specific files), not the whole protocol.

## 8. Implementation discipline

Execute approved requirements; do not invent product requirements. Prefer the smallest coherent change and repository conventions. Validate and authorize server-side at trust boundaries; fail closed; parameterized data access; no secrets in source/logs/errors; timeouts and bounded retries on external calls; least privilege for runtime and CI identities; no new dependency without explicit need and review.

Shared VPS/GHCR deployment (SOHMA-style): read `.ai/deployment-standard.md` (and `.ai/platforms/bneli-vps.md` for `*.bneli.tech`) only when the architecture targets it. Live VPS changes are production changes (Production Gate). Never commit a real token.

### Verification cadence

Batch edits, then verify. Iterate on the affected test/file; run the full suite, typecheck, lint and build **once** before completion. Limit output (tail/failures only). If the same test fails twice for the same reason, diagnose from the error instead of re-running.

## 9. Completion

Complete only when applicable items of `.ai/policies/definition-of-done.md` hold: acceptance criteria, appropriate tests/build/lint/type checks, review per §7, security review when required (no unresolved Critical/High without explicit human risk acceptance), docs and Memory Bank updated, CI passing, PR ready for human review.

Artifacts scale with the track: `TASK` = short `plan.md` only (no PRD, spec, architecture, threat model or retrospective unless security-sensitive); `BUGFIX` = root cause + plan + regression test (retrospective only if non-trivial); `FEATURE`+ = full artifact set.

## 10. Continuity (cross-AI)

`state.json`, Git and approved artifacts are authoritative; `session-handoff.md` is context only. Checkpoint cadence: `TASK`/`BUGFIX` — once at the end of the task (and before a deliberate worker switch); `FEATURE`+ — at meaningful milestones after fresh verification, not every small unit. A new worker follows `.ai/workflows/resume.md` before editing and produces a Resume Report. Changing workers never resets gates or expands scope. No secrets or sensitive records in handoffs/checkpoints.

CLI: `python tools/aip.py checkpoint|handoff|resume ...`

## 11. Memory Bank

`.tasks/` = what we are doing and what happened. `.memory-bank/` = what is now durably true. At the end, promote only durable architecture/integration/security/ops knowledge — short, to the relevant document.

## 12. Commands

`INIT PROJECT` → `.ai/workflows/init-project.md` · `INIT EXISTING PROJECT` → `init-existing-project.md` · `RESUME` → `resume.md` · hotfix / bug / task / feature / epic → `.ai/workflows/<name>.md`. Security-sensitive: overlay `security-sensitive-change.md`. Production/destructive: overlay `production-change.md`.
