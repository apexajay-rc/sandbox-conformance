# Sandbox Conformance — Task Register

**Document:** `governance/TASK_REGISTER.md`  
**Status:** Initial template  
**Purpose:** Repository-side index of active and recently completed GitHub Issues.

---

## How to use this register

- Every non-trivial task has a GitHub Issue. The issue is the detailed discussion and decision record.
- Add one concise row here for each active task and link its GitHub Issue.
- Do not duplicate issue descriptions, implementation reports, or review reports in this file.
- Update the status when the task changes stage and remove or archive old completed entries during periodic maintenance.
- A task marked `APPROVED` has explicit project-owner approval for the stated scope; an issue's existence does not imply approval.
- Do not mark work `ACCEPTED` until the project owner has accepted it.

## Status values

| Status | Meaning |
|---|---|
| `PROPOSED` | Recorded; not approved for implementation. |
| `APPROVED` | Scope and acceptance criteria approved by the project owner. |
| `IN_PROGRESS` | Authorized work is active. |
| `BLOCKED` | Waiting for a decision, access, input, or dependency. |
| `READY_FOR_REVIEW` | Implementation report and diff are ready for review. |
| `ACCEPTED` | Result accepted by the project owner. |
| `REJECTED` | Work or proposal rejected. |
| `DEFERRED` | Intentionally postponed. |

## Active tasks

| Issue | Task | Risk | Status | Responsible agent | Acceptance / artifact links | Last updated |
|---|---|---|---|---|---|---|
| TBD | Perform read-only repository baseline audit and replace provisional facts in `PROJECT_STATE.md` with verified information | High | PROPOSED | Architecture + Implementation; owner coordinates | Pending repository access | 2026-12-11 |
| TBD | Reconcile `THREAT_MODEL.md` and `TEST_CONTRACTS.md` with the actual implementation and existing verdict semantics | High | BLOCKED | Research + Architecture + Reviewer | Requires baseline audit | 2026-12-11 |

> The `TBD` entries above are proposed register items, not existing GitHub Issues. Create their Issues and replace `TBD` with the actual issue numbers and links before implementation starts.

## Recently completed tasks

_No accepted tasks recorded in this initial register._

## Task entry template

| Issue | Task | Risk | Status | Responsible agent | Acceptance / artifact links | Last updated |
|---|---|---|---|---|---|---|
| [#NN](ISSUE_URL) | Concise outcome | Low / Medium / High | PROPOSED | Agent / owner | Links | YYYY-MM-DD |
