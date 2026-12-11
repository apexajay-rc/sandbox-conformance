# Sandbox Conformance — Project State

**Document:** `governance/PROJECT_STATE.md`  
**Snapshot date:** 2026-12-11  
**Status:** PROVISIONAL — repository baseline not yet verified  
**Authority:** This file becomes the project's current-state record only after its facts have been checked against the repository.

> **Important:** The repository could not be inspected through the connected GitHub account during preparation of this draft, and no source archive was available in the files surfaced in this conversation. The information below records the project definition and decisions already supplied in the project discussions. It does not claim that any particular source file, test, adapter, workflow, or feature has been verified in the repository.

---

## 1. Project identity

**Name:** Sandbox Conformance  
**Type:** Experimental Linux security conformance-testing framework.

**Project purpose:** Evaluate whether sandbox runtimes enforce selected restrictions through controlled adversarial probes, unsandboxed baseline calibration, and host-side evidence verification.

The intended security surfaces include:

- Filesystem access and modification.
- Network access.
- Inter-process communication (IPC).
- Environment-variable and environment-data exposure.

Results must be limited to the runtime, version, configuration, host, kernel, and test conditions actually evaluated. A finite test suite does not establish that a sandbox is universally secure.

## 2. Intended technical approach

The project has been described as using:

| Area | Intended responsibility | Verification status |
|---|---|---|
| Python orchestration and reporting | Coordinate test execution and produce reports | Described in project context; repository implementation not inspected |
| Rust adversarial probe | Perform controlled operations that test sandbox restrictions | Described in project context; repository implementation not inspected |
| Sandbox adapters | Configure or invoke different runtimes through a common testing workflow | Described in project context; actual adapters and supported runtimes not inspected |
| Host-side fixtures and evidence verification | Establish expected conditions and independently verify observed effects | Described in project context; implementation not inspected |
| Verdict classification | Interpret baseline, sandbox execution, and evidence | Described in project context; actual verdict definitions and code not inspected |

This table describes the intended approach, not a verified module map. Replace it with actual paths, symbols, interfaces, and test coverage after repository inspection.

## 3. Operating decisions currently supplied by the project owner

The following are project-governance decisions, not claims about implementation status:

- Four independent AI-agent roles are used: Research and Learning, Systems Architecture, Implementation Engineering, and Independent Security and Quality Review.
- No additional paid APIs, subscriptions, or paid agent services are to be required.
- GitHub Issues and a repository-side task register are both used for work tracking.
- Implementation work is performed directly on `main` unless the owner changes this decision.
- Only one writer may change the repository at a time.
- Implementation changes remain uncommitted until the owner explicitly approves the exact diff.
- Pushing, merging, releases, and public security claims require explicit owner authorization.
- The Implementation Agent must explain what changed, why it was necessary, its advantages and disadvantages, side effects, and validation results before requesting commit approval.
- High-risk security changes require independent review.
- The initial threat-model assumption is that unprivileged code executes inside the sandbox and attempts to violate its restrictions; the host OS and kernel are treated as trusted. See `docs/THREAT_MODEL.md`.

## 4. Verified implementation inventory

**No implementation inventory is verified in this snapshot.** Populate this section only after inspecting the current repository and recording the exact commit examined.

| Item | Verified value | Evidence / location |
|---|---|---|
| Repository URL and access | Pending verification | Pending |
| Default branch | Pending verification | Pending |
| Commit SHA inspected | Pending verification | Pending |
| Working-tree status | Pending verification | Pending |
| Top-level source tree | Pending verification | Pending |
| Python entry points and package layout | Pending verification | Pending |
| Rust workspace and crates | Pending verification | Pending |
| Probe inventory | Pending verification | Pending |
| Sandbox adapters and supported runtime versions | Pending verification | Pending |
| Host-side fixtures and evidence schema | Pending verification | Pending |
| Verdict categories and classification logic | Pending verification | Pending |
| Unit and integration test inventory | Pending verification | Pending |
| CI workflows and latest observed status | Pending verification | Pending |
| Known bugs and security limitations | Pending verification | Pending |

## 5. Current milestone

**Milestone:** Establish a verified repository baseline and approve the governance set before substantive engineering work continues.

The baseline audit must:

1. Confirm repository identity, access, default branch, and current commit.
2. Record `git status --short` and any pre-existing uncommitted changes.
3. Inspect the top-level tree and all relevant source, test, configuration, and documentation directories.
4. Identify Python orchestration entry points, dependencies, and test commands.
5. Identify Rust workspace members, probe interfaces, build requirements, and test commands.
6. Inventory adapters, their runtime versions, configuration, and isolation assumptions.
7. Trace a complete test lifecycle from contract or task input through baseline, sandbox execution, host-side verification, verdict, and report.
8. Inspect how invalid, unsupported, inconclusive, and failed tests are distinguished, without changing their meaning.
9. Run only safe, authorized baseline checks and record their actual output.
10. Update this document with verified facts and links to the evidence.

The baseline audit is not permission to redesign or refactor the implementation.

## 6. Open questions requiring repository evidence

- What exact runtime integrations currently exist, and which have actually been executed?
- What is the current probe inventory across filesystem, network, IPC, and environment restrictions?
- How is the unsandboxed baseline executed, isolated, and judged?
- Which observations are collected inside the sandbox, and which are verified independently on the host?
- What is the current verdict vocabulary and where is it implemented?
- How are timeouts, crashes, unsupported capabilities, environmental prerequisites, and cleanup failures represented?
- What test coverage exists for the orchestration, Rust probe, adapters, evidence verifier, and verdict logic?
- What are the current limitations of host/kernel compatibility and runtime configuration?

Do not answer these questions by inference. Inspect code, configuration, documentation, and reproducible test output.

## 7. Known access limitation at preparation time

The connected GitHub integration returned `404` when asked to read `apexajay-rc/sandbox-conformance`, and the installed-repository search did not find that repository. This does **not** prove that the repository is deleted or public/private; it means the repository could not be verified through that connection in this session.

The snapshot must remain provisional until the owner provides accessible repository content or a working repository connection and the baseline audit is completed.

## 8. Update rules

- Update this file after accepted milestones, architecture changes, new runtime integrations, material test-coverage changes, and verified changes in project status.
- Record the commit SHA or other precise baseline to which the snapshot applies.
- Distinguish `implemented`, `tested`, `reviewed`, `accepted`, `proposed`, and `planned` work.
- Do not describe a task as implemented merely because a patch was generated.
- Do not describe a test as passing unless it was executed and its result inspected.
- Keep historical decisions in ADRs or decision records; do not turn this file into a chronological chat log.
- The Implementation Agent may prepare updates; the project owner approves the accepted project state.

---

## 9. Current state summary

Sandbox Conformance has a defined project purpose and a proposed Python/Rust/adapters/evidence-based approach. Its actual repository structure, implemented capabilities, test results, runtime coverage, and current defects have **not yet been verified in this snapshot**. The immediate next technical activity is a read-only repository baseline audit, not a feature implementation.
