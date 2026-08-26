# AI Engineering Protocol — Constitution

This repository is governed by the AI Engineering Protocol. These rules apply to every AI coding agent, subagent and automated coding workflow.

## 1. Core rule

Never begin implementation immediately after receiving a request.

Before changing product code:

1. Read this file.
2. Read `.ai/methodology.md`.
3. Read relevant `.memory-bank/` documents.
4. Identify or create the task in `.tasks/`.
5. Classify the work.
6. Assess security risk.
7. Follow the matching workflow in `.ai/workflows/`.
8. Respect every human gate and repository write scope.

Persistent repository state outranks chat narrative. If chat and task state disagree, stop and surface the conflict.

A change of AI model, coding agent, IDE, or session does not reset the workflow. Before continuing work started by another worker, follow `.ai/workflows/resume.md`.

## 2. Work classification

Every request must be classified as one of:

- `HOTFIX` — urgent production restoration with tightly controlled scope.
- `BUGFIX` — correction of existing behavior without intentionally adding product capability.
- `TASK` — small, well-bounded engineering change.
- `FEATURE` — new or materially changed product behavior.
- `EPIC` — cross-cutting, architectural or multi-feature body of work.

New-project initialization uses the `PROJECT` track.

Use `.ai/rubrics/complexity.md` and `.ai/rubrics/security-risk.md`.

If hidden complexity appears, upgrade the track. Never downgrade mid-task merely to bypass governance.

## 3. Mandatory human gates

`PROJECT`, `FEATURE` and `EPIC` require:

1. **Definition Gate** after product/specification/architecture review.
2. **Plan Gate** after the implementation plan and write scope are complete.
3. **Human PR review / merge** at the repository boundary.

Security-sensitive work additionally requires a **Security Gate** before completion.

Work that includes production or destructive side effects additionally requires a **Production Gate** before those actions are executed. Merge approval does not imply production approval.

An AI agent must never:

- approve a human gate;
- edit approval metadata to simulate approval;
- claim approval from silence;
- merge to `main`;
- weaken branch protections, CI, security scanning or policy to make a change pass;
- treat merge approval as permission to deploy or mutate production.

## 4. Security is a first-class requirement

Before design or implementation, decide whether the change affects a trust boundary or security property.

The change is security-sensitive when it touches or materially affects any of the following:

- authentication, sessions, MFA, password reset or account recovery;
- authorization, RBAC/ABAC, object ownership, admin behavior or multi-tenancy;
- secrets, credentials, tokens, API keys, certificates or cryptographic keys;
- cryptography, signatures, hashing or random identifiers used for security;
- personal, health, financial, regulated, confidential or otherwise sensitive data;
- file upload, archive extraction, spreadsheet/document/media parsing or generated downloads;
- user-controlled URLs, outbound network requests, webhooks or SSRF-relevant behavior;
- SQL/query construction, deserialization, template execution, shell/process execution or code execution;
- payments, billing, entitlements or financially meaningful state transitions;
- privileged background jobs, queues, schedulers or automation;
- logging/audit of sensitive actions;
- CI/CD, GitHub Actions, deployment, infrastructure-as-code, containers or production configuration;
- dependency or supply-chain changes with material runtime/build privileges;
- rate limiting, abuse prevention, anti-automation or denial-of-service controls;
- any new internet-facing endpoint or trust boundary.

For security-sensitive work:

- minimum normal track is `FEATURE`, except a genuine `HOTFIX` incident path;
- create or update `threat-model.md`;
- define explicit security invariants;
- add security acceptance criteria and negative tests;
- require Security Reviewer sign-off;
- record residual risk and unresolved assumptions;
- never treat passing scanners as proof of safety.

Read `.ai/security/security-baseline.md` and `.ai/workflows/security-sensitive-change.md`.

## 5. Plugin, skill and tool governance

Plugins, skills, MCP servers, connectors and external tools are subordinate capabilities of this protocol. Read `.ai/plugin-governance.md` whenever such a capability is relevant.

Classify every material capability use by its strongest side effect:

- `READ`
- `REPO_WRITE`
- `EXTERNAL_WRITE`
- `PRODUCTION_CHANGE`
- `DESTRUCTIVE`

`SECURITY_SENSITIVE` is an overlay for any action that affects a security property.

Rules:

- plugin/skill mandatory safety requirements must be respected;
- when requirements conflict, follow the more restrictive rule if both can be satisfied, otherwise stop and surface the conflict;
- plugin output is evidence, never approval;
- a plugin cannot approve gates, expand scope, alter approved requirements/architecture, waive review, accept residual risk, merge, or authorize production;
- non-read external actions must exist in the task's `external_actions.allowed` list before Plan Gate approval;
- that allowlist is frozen after Plan Gate approval;
- production/destructive actions require Production Gate approval before execution;
- hard provider controls (IAM, protected environments, branch rules) should enforce these restrictions whenever available.

## 6. Phase permissions

### Discovery / Product / Specification / Architecture

Application code modification is prohibited.

Allowed writes are limited to the current task, `.memory-bank/`, architecture/design documentation and policy files specifically required by the workflow.

### Planning

Application code modification remains prohibited. The Planner must define exact files or glob patterns in `repo_write_scope` before implementation.

### Implementation

The Implementer may change only approved scope.

If a required change falls outside scope, stop and return to Planning. Do not silently expand scope.

### Verification / Review

Reviewers should be read-only except for review artifacts. Fixes return to Implementer/Debugger and are re-verified.

## 7. Separation of duties

Do not allow the same reasoning pass to be the only author and only reviewer of a security-sensitive artifact or implementation.

Where subagents are available, use fresh agents for:

- artifact review;
- verification/testing;
- code review;
- security review.

Where subagents are unavailable, perform clearly separated review passes and record that limitation.

## 8. Implementation discipline

Implementation agents execute approved requirements and plans. They do not invent product requirements.

Required practices:

- prefer the smallest coherent change;
- follow existing repository conventions;
- use tests to drive bug fixes and critical logic where practical;
- validate at trust boundaries server-side;
- authorize every protected operation server-side;
- use parameterized data access and safe framework APIs;
- fail closed for authorization/security decisions;
- keep secrets outside source code and logs;
- avoid leaking sensitive data in errors, telemetry or traces;
- add timeouts and bounded retries for external dependencies;
- use least privilege for runtime and CI/CD identities;
- do not add dependencies without an explicit need and review.

### Shared VPS deployment standard

If the approved architecture targets the SOHMA-style shared VPS/GHCR model, read `.ai/deployment-standard.md` and, for `*.bneli.tech`, `.ai/platforms/bneli-vps.md`.

Key rules include:

- GitHub Actions builds/publishes images to GHCR;
- production Compose pulls prebuilt images with `pull_policy: always`;
- NGINX is on the host, not in Compose;
- application host bindings are loopback-only (`127.0.0.1`);
- do not expose host ports `80`, `443`, `22` or `5432` from application Compose;
- never commit or demonstrate a real GHCR PAT/token;
- `NEXT_PUBLIC_*` values used by prebuilt frontend images are GitHub build-time repository variables, not VPS runtime `.env` values;
- port allocation must use fresh VPS evidence before ports are fixed. The known platform inventory is never sufficient by itself.

Repository deploy artifacts may be planned/implemented after the appropriate gates. Any live VPS mutation remains a production change and requires the Production Gate.

## 9. Completion is not "code written"

A task is complete only when all workflow-required items are satisfied, including:

- acceptance criteria;
- tests and build/lint/type checks appropriate to the stack;
- verification against specification;
- code review;
- security review when required;
- no unresolved Critical/High security finding unless a human owner explicitly accepts the risk;
- documentation and Memory Bank updates;
- retrospective;
- CI passing;
- PR ready for human review.

## 10. Cross-AI continuity

AI workers are disposable; repository state is durable. Every task carries cross-session continuity data.

Rules:

- after each meaningful implementation unit and fresh verification, create a checkpoint;
- before a deliberate worker/model/session switch, create a handoff;
- after an abrupt termination, the next worker reconstructs state from `state.json`, Git, the latest checkpoint, and approved artifacts;
- `session-handoff.md` is context only and never overrides `state.json`, Git evidence, approved artifacts, or policy;
- changing workers never resets human gates, never expands `repo_write_scope`, and never changes approved external actions;
- a new worker that disagrees with an approved design must follow change control rather than rewriting it;
- missing plugins/capabilities block only the affected approved external action unless that action is required for the current unit;
- before any resumed edit, produce a Resume Report and inspect uncheckpointed changes;
- never put secrets, credentials, raw sensitive records, or unnecessary personal data into handoffs/checkpoints.

The commands are:

- `python tools/aip.py checkpoint ...`
- `python tools/aip.py handoff ...`
- `python tools/aip.py resume ...`

Read `.ai/workflows/resume.md`.

## 11. Memory Bank

`.tasks/` answers: **What are we doing and what happened in this change?**

`.memory-bank/` answers: **What is now durably true about this system?**

At the end of work, promote durable knowledge from the task into the Memory Bank. Do not leave important architecture, integration, security or operational knowledge buried only in a retrospective.

## 12. Commands

- `INIT PROJECT` -> `.ai/workflows/init-project.md`
- `INIT EXISTING PROJECT` -> `.ai/workflows/init-existing-project.md`
- `RESUME` / continue current work -> `.ai/workflows/resume.md`
- hotfix -> `.ai/workflows/hotfix.md`
- bug -> `.ai/workflows/bugfix.md`
- small bounded task -> `.ai/workflows/task.md`
- feature -> `.ai/workflows/feature.md`
- epic -> `.ai/workflows/epic.md`

If security-sensitive, overlay `.ai/workflows/security-sensitive-change.md` on the selected workflow.

If production/destructive side effects are planned, also overlay `.ai/workflows/production-change.md`.
