# Sandbox Conformance — Development Governance

**Document:** `governance/DEVELOPMENT_GOVERNANCE.md`  
**Status:** Draft for project-owner approval  
**Applies to:** Human project owner and the four specialist AI-agent threads  
**Repository workflow:** Direct work on `main`; no commit without explicit approval  
**Work tracking:** GitHub Issues plus `governance/TASK_REGISTER.md`

---

## 1. Purpose

This document defines how work enters Sandbox Conformance, receives approval, is researched and designed when necessary, is implemented and validated, undergoes independent review, and becomes accepted project work.

It supplements, and does not replace:

- `governance/HUMAN_RESPONSIBILITIES.md` — human project-owner responsibilities.
- `governance/AI_AGENT_ROLES.md` — the four agents' mandates and restrictions.
- `governance/DECISION_AUTHORITY.md` — decision rights and approval requirements.
- `governance/PROJECT_STATE.md` — the verified snapshot of project status.
- `docs/THREAT_MODEL.md` — security assumptions and scope.
- `docs/TEST_CONTRACTS.md` — test validity and evidence requirements.

Where this document appears to conflict with another approved governance document, agents must identify the conflict and request a human decision. They must not silently choose the interpretation that grants them more authority.

## 2. Work tracking: GitHub Issues and repository register

Both tracking mechanisms are used, but they serve different purposes:

- **GitHub Issues** hold the task discussion, acceptance criteria, decisions, links, review findings, and closure history. An issue is the detailed task record.
- **`governance/TASK_REGISTER.md`** is a concise repository-side index of active and recently completed work. It points to issues and deliverables; it must not duplicate the full issue discussion.

Every non-trivial task must have a GitHub Issue and a corresponding register entry before implementation begins. Small spelling or formatting corrections may be grouped into an existing approved documentation task.

A task record should identify:

1. Problem or question.
2. Desired outcome and reason it matters.
3. Scope: included work and explicit exclusions.
4. Acceptance criteria that can be checked.
5. Relevant security contracts, threat assumptions, and architecture.
6. Risk level and whether independent review is mandatory.
7. Dependencies, environment requirements, and restrictions.
8. Agent responsible for the next action.
9. Human decisions and approvals already granted.
10. Links to implementation diffs, test evidence, research, and review reports.

An agent may draft an issue or propose a task-register entry. Creating or changing project scope does not itself approve implementation.

## 3. Task status model

Use the following statuses consistently in the task register and, where practical, issue labels or issue-body status fields:

| Status | Meaning |
|---|---|
| `PROPOSED` | A possible task has been recorded but has not been approved for implementation. |
| `APPROVED` | The project owner has approved its scope and acceptance criteria. |
| `IN_PROGRESS` | Authorized work is actively being performed. |
| `BLOCKED` | Work cannot proceed without a decision, missing input, access, or dependency. |
| `READY_FOR_REVIEW` | Implementation and its change-impact report are ready for required review and human evaluation. |
| `ACCEPTED` | The project owner has accepted the result and any stated limitations. |
| `REJECTED` | The project owner has decided not to accept or continue the proposed work. |
| `DEFERRED` | The task is intentionally postponed. |

A task must not be marked `ACCEPTED` merely because code compiles or tests pass. Acceptance is a human decision based on the task's criteria, evidence, review requirements, and remaining risks.

## 4. Risk classification and review gates

Classify each task before implementation:

- **Low risk:** spelling, formatting, comments, and clearly behaviour-preserving internal changes.
- **Medium risk:** ordinary feature work, orchestration changes, parsers, report formatting, lifecycle handling, or shared interfaces that do not alter security semantics.
- **High risk / security-sensitive:** threat-model assumptions, test-contract meaning, probe behaviour, sandbox policy, baseline validity, verdict classification, host-side evidence collection, privileged execution, new runtime integrations, or claims about security results.

Independent Security and Quality Review is mandatory for high-risk and security-sensitive work, consistent with `AI_AGENT_ROLES.md` and `DECISION_AUTHORITY.md`. Medium-risk work receives focused review when its interfaces, failure modes, or consequences warrant it. Low-risk work still receives diff inspection and applicable automated checks.

If the risk is uncertain, treat it as high until the uncertainty is resolved.

## 5. Standard task lifecycle

### Stage 1 — Intake

1. Record the proposed work in a GitHub Issue.
2. Add or update its row in `governance/TASK_REGISTER.md`.
3. Identify the problem, desired result, initial scope, dependencies, and risk.
4. Do not begin implementation merely because an agent has suggested the task.

### Stage 2 — Research and clarification

Use the Research and Learning Agent when the task depends on unfamiliar Linux mechanisms, runtime behaviour, external projects, standards, or disputed technical claims.

The research output must distinguish sourced facts, repository observations, experimental observations, hypotheses, interpretations, and recommendations. A proposed experiment must not be described as executed unless it was actually run.

### Stage 3 — Architecture, where needed

Use the Systems Architecture Agent when a task changes component boundaries, data flow, execution lifecycle, evidence provenance, report schemas, external interfaces, or security-sensitive design.

The Architecture Agent prepares a proposal and alternatives. A consequential design becomes authoritative only after the project owner approves it. Record the approved decision as an ADR when it has lasting architectural consequences.

Routine changes with already-settled requirements do not need an architecture exercise.

### Stage 4 — Human approval of scope

Before implementation, the project owner approves:

- The task objective and scope.
- Acceptance criteria.
- Any security, architecture, interface, dependency, or environment decisions that require approval.
- The permitted test environment and operations.

The approval applies only to the stated task and scope. It is not blanket authority for adjacent refactors or unrelated improvements.

### Stage 5 — Implementation on `main`

The project owner has selected direct work on the repository's `main` branch. Accordingly:

- The Implementation Agent may modify only files within the approved task scope.
- Work remains uncommitted until the project owner explicitly approves the exact change set for commit.
- No agent may create a commit, push, merge, tag, or release independently.
- Do not use a GitHub file-writing operation or other tool that creates a commit as a substitute for an uncommitted working-tree edit.
- Do not create a feature branch unless the project owner changes this policy.

**Single-writer rule:** Only one agent or human may make repository changes at a time. While the Implementation Agent is writing, other agents must remain read-only. The Reviewer examines a stable diff after implementation pauses. This prevents independent threads from overwriting one another's work on the shared `main` branch.

Before editing, the Implementation Agent must inspect and report:

- Current branch and commit (`git branch --show-current`, `git rev-parse HEAD`).
- Existing working-tree state (`git status --short` and relevant `git diff`).
- The files and interfaces expected to change.

If unrelated or unexplained pre-existing changes are present, stop and report them. Do not reset, clean, stash, overwrite, or discard them. Preserve user changes. If the baseline changes during the task, stop and reconcile before continuing.

### Stage 6 — Validation

Run checks relevant to the changed components. Depending on the task, these may include formatting, linting, type or compile checks, unit tests, integration tests, adapter tests, and controlled end-to-end tests.

The report must distinguish:

- Checks actually executed and their actual results.
- Checks not executed and why.
- Tests that passed, failed, were skipped, or were inconclusive.
- Behaviour inferred from inspection rather than demonstrated by execution.

Security-sensitive tests must follow the approved test contracts and run only in an authorized, appropriately isolated environment. Privileged, destructive, host-security-affecting, or host-availability-affecting operations require the approvals defined in `DECISION_AUTHORITY.md`.

### Stage 7 — Implementation change-impact report

Every non-trivial implementation must provide a report before asking for commit approval. It must explain:

1. Exact files, functions, interfaces, and behaviours changed.
2. Why each meaningful change was necessary.
3. The implementation approach and alternatives considered.
4. Advantages and disadvantages (pros and cons).
5. Side effects on existing components, interfaces, outputs, and workflows.
6. Security implications and new or changed assumptions.
7. Tests added or changed, commands executed, and actual results.
8. Known limitations, remaining risks, and unverified behaviour.
9. The exact diff or a reliable way to inspect it.
10. A proposed commit message, without creating the commit.

The report must not claim success beyond the evidence available.

### Stage 8 — Independent review

For mandatory-review tasks, the Independent Security and Quality Reviewer must inspect the actual diff, relevant source, tests, and evidence rather than relying only on the Implementation Agent's summary.

The review must look for counterexamples, alternative explanations, false positives, false negatives, invalid baselines, weak evidence, cleanup failures, and unintended side effects. Findings must include severity, confidence, evidence, impact, and recommended action.

The Reviewer recommends; the project owner decides whether findings are fixed, accepted as limitations, or rejected. No agent may approve its own consequential work.

### Stage 9 — Human acceptance and commit authorization

The project owner checks the acceptance criteria, diff, implementation report, test results, required independent review, and outstanding risks.

A commit requires explicit approval of the exact change set. If the diff changes after approval, approval must be renewed. Staging with `git add` also requires approval under the project's current decision-authority draft. The commit must not include unrelated working-tree changes.

Pushing to GitHub requires separate explicit approval. Releases, tags, and public security claims remain under the project owner's authority.

### Stage 10 — Close-out and state update

After acceptance:

- Update the GitHub Issue and task register.
- Record relevant decisions or ADRs.
- Update `PROJECT_STATE.md` with verified changes only.
- Link tests, evidence, implementation reports, and review reports.
- Record limitations and deferred work rather than silently omitting them.

## 6. Main-branch safety controls

Direct uncommitted work on `main` is the selected workflow, but it removes the isolation normally provided by feature branches. The following controls are therefore mandatory:

- One writer at a time.
- Inspect the starting commit and working tree before every task.
- Do not overwrite unrelated changes.
- Keep each task's diff focused and reviewable.
- Do not stage, commit, push, reset, rebase, clean, or force-update refs without the required explicit approval.
- Pause if the base commit or working tree changes unexpectedly.
- Keep test outputs and generated artifacts out of source control unless the task explicitly requires them.
- Never use repository APIs that immediately write and commit files before commit approval.

The project owner may later replace this workflow with feature branches or worktrees if concurrent work or rollback requirements make direct-main editing unsafe.

## 7. Completion criteria

A task is ready for acceptance only when:

- The approved scope has been addressed.
- Acceptance criteria have been checked.
- The actual diff is available and understandable.
- The change-impact report is complete.
- Relevant automated and manual checks have been run or explicitly marked as not run.
- Mandatory independent review is complete.
- Remaining defects, risks, and limitations are visible.
- Repository records and project state are ready to be updated.

Only the project owner can mark the task accepted.

## 8. Zero-budget requirement

The workflow must not require paid APIs, subscriptions, agent frameworks, or paid hosted infrastructure. Prefer local Python, Rust, Git, free repository features, and available free CI allowances. Do not assume free-tier limits are permanent; check current official terms when a proposed workflow materially depends on them.

---

## 9. Governing principle

**No implementation without approved scope; no commit without approval of the exact diff; no security conclusion without valid evidence; no task is complete until the project owner accepts it.**
