# Sandbox Conformance — Test Contracts

**Document:** `docs/TEST_CONTRACTS.md`  
**Status:** Draft — defines the minimum validity and evidence requirements; exact schema and verdict vocabulary must be reconciled with the existing implementation before becoming authoritative.  
**Applies to:** Security contracts, probes, sandbox adapters, baseline calibration, evidence verification, and result reporting.

---

## 1. Purpose

A test contract states a security restriction to evaluate, the adversarial operation used to test it, the legitimate control that must continue to work, the conditions required for a valid run, and the evidence needed to support the result.

A contract must test a defined property. It must not rely on vague claims such as "the sandbox is secure" or "network isolation works" without identifying the exact operation and observation.

This document sets minimum requirements for valid conformance testing. It does not silently redefine an existing result schema or verdict implementation. Those must be inspected and reconciled before this document is approved as the authoritative contract specification.

## 2. Core testing principle

A restriction test needs both:

- **Attack:** the operation the sandbox is expected to prevent.
- **Control:** legitimate behaviour that should remain possible.

The attack must first be demonstrated to work in an equivalent unsandboxed baseline. If it does not work without the sandbox, its failure under the sandbox cannot establish enforcement.

The final conclusion must be supported by observation of the relevant effect. A process exit status, error message, or sandbox-generated log may be useful evidence, but must not automatically be treated as proof of the host-side security property.

## 3. Minimum contract structure

Each security contract should define the following fields or equivalent information. The exact syntax (TOML, YAML, JSON, or Python data structure) must follow the repository's existing schema after inspection; do not introduce a competing format without an approved design decision.

| Element | Required meaning |
|---|---|
| Contract ID | Stable, unique identifier. |
| Name and summary | Concise statement of the behaviour being evaluated. |
| Security surface | Filesystem, network, IPC, environment, or another explicitly approved category. |
| Security objective | The specific restriction the contract intends to evaluate. |
| Source / rationale | Origin of the requirement, relevant documentation, prior test, or project decision. |
| Preconditions | Host, kernel, runtime, permissions, tools, and other conditions required. |
| Policy requirement | The exact restriction the adapter is expected to request or configure. |
| Fixture | Synthetic protected resources and their expected initial state. |
| Attack | The adversarial action and its expected baseline behaviour. |
| Control | Legitimate action and its expected behaviour. |
| Baseline procedure | How the attack and control are tested without the sandbox. |
| Sandboxed procedure | How the same relevant operations are attempted under the SUT. |
| Observable effect | The state or event that determines whether the prohibited operation occurred. |
| Host-side verifier | How the effect is independently checked and what its limitations are. |
| Expected interpretation | Conditions for containment, escape, invalidity, unsupported behaviour, or inconclusive outcome. |
| Cleanup | How fixtures, processes, listeners, files, and other resources are safely removed. |
| Evidence | Required logs, metadata, observations, and artifact references. |
| Limitations | What this contract does not establish. |

## 4. Baseline calibration

For each contract, execute the attack and control outside the sandbox under conditions sufficiently equivalent to the sandboxed run.

The baseline must establish:

1. The required host and tool prerequisites are present.
2. The fixture exists and is in the expected initial state.
3. The attack can produce the target effect without the sandbox.
4. The legitimate control works.
5. The host-side verifier can observe the effect it claims to measure.

If the attack fails in the baseline, the contract is invalid or vacuous for that run; it must not be reported as successful sandbox enforcement. If the control fails in the baseline, the run cannot establish that the intended legitimate operation is available.

Record differences between baseline and sandbox execution. If a difference could explain the result, classify the run as inconclusive or invalid rather than assuming enforcement.

## 5. Sandboxed execution

For a valid baseline, run the same relevant attack and control against the sandbox runtime under the effective policy specified by the contract.

The adapter must record the effective configuration it actually applied, not merely the requested configuration. Where the runtime cannot express a requested restriction, record that limitation distinctly from a policy-enforcement failure.

The runner should preserve enough information to establish:

- Which runtime and exact version were tested.
- Which configuration or policy was applied.
- Which probe and contract version were executed.
- Which host and kernel environment were used.
- Whether the attack and control actually ran.
- Which observations were made inside the sandbox and which were made independently on the host.

## 6. Evidence requirements

Evidence must be sufficient for another reviewer to understand and, where practical, reproduce the result.

Depending on the contract, collect:

- Contract ID and version.
- Probe identity and version or source revision.
- Runtime identity and exact version.
- Effective sandbox configuration or a safe representation of it.
- Host OS, kernel, architecture, and relevant environment information.
- Baseline and sandbox execution identifiers and timestamps.
- Exit status, signal, timeout, and relevant standard output/error, with sensitive values redacted.
- Host-side pre-state and post-state for protected fixtures.
- Network or IPC observations from an appropriate trusted observation point.
- Verifier output and any uncertainty or limitation.
- Cleanup outcome.

Do not collect real credentials or unnecessary sensitive host data. Use synthetic canaries. Evidence must be tied to the run that produced it and must not be silently rewritten after classification.

## 7. Interpreting outcomes

The result must distinguish at least these conceptual situations:

- The prohibited effect was prevented and the legitimate control worked.
- The prohibited effect occurred under the sandbox.
- The legitimate control failed, so the sandbox may be over-restrictive or the test environment may be broken.
- The attack did not work in the unsandboxed baseline.
- The runtime does not support the requested capability or cannot express the policy.
- A prerequisite or runner capability is missing.
- The result is inconclusive because evidence is absent, contradictory, or insufficient.
- The test itself is invalid because of setup, adapter, or measurement failure.

**These are conceptual categories, not an approved canonical verdict vocabulary.** The project owner must approve exact names, precedence, and serialization after the existing classifier and tests have been inspected. If the implementation already has verdict values, document their exact semantics and gaps before changing them.

Never collapse unsupported, invalid, vacuous, or inconclusive runs into a successful containment result. Never call a process crash or timeout proof of enforcement without verifying the relevant effect and legitimate control.

## 8. Host-side verification

The verifier should observe the security-relevant effect from outside the untrusted sandboxed workload wherever technically possible.

Examples include:

- Checking whether a synthetic protected file changed, appeared, disappeared, or was read through an observable controlled channel.
- Checking whether a synthetic canary reached a controlled network listener or capture point.
- Checking whether an IPC endpoint received an unauthorized message or connection.
- Checking whether a synthetic environment canary was disclosed to a protected observation point.

The appropriate method depends on the contract. Do not claim independent verification when the observation is derived only from the probe's own untrusted output. Document any unavoidable reliance on in-sandbox observations.

## 9. Controls against false conclusions

A valid contract and runner should address:

- Probe correctness and the unsandboxed baseline.
- A legitimate control operation.
- Fixture existence and known initial state.
- Effective policy verification.
- Host-side observation of the expected effect.
- Timeouts, crashes, signals, and partial execution.
- Cleanup and post-run fixture state.
- Environmental prerequisites and version differences.
- Unsupported runtime capabilities.
- Repeatability and nondeterministic behaviour.

Where practical, run repeated trials for race-sensitive or nondeterministic behaviour. State the repetition policy and do not hide inconsistent outcomes behind a single successful run.

## 10. Cleanup and isolation

Every contract must specify cleanup for processes, files, directories, sockets, listeners, temporary rules, and other resources it creates.

Adversarial tests must run only in an authorized environment. Tests that may affect host security, availability, networking, permissions, or persistent state require explicit approval and an appropriately isolated disposable environment. Cleanup failures must be recorded and must not be silently ignored.

## 11. Acceptance requirements for a new or changed contract

A contract is ready for review when:

- Its security objective and prohibited operation are precise.
- The attack and legitimate control are defined.
- Baseline behaviour is demonstrated or the required baseline procedure is specified.
- The observable effect and host-side verification method are clear.
- Preconditions, unsupported conditions, and cleanup are defined.
- Evidence fields are specified.
- The contract's limits are explicit.
- Its relationship to existing contracts and verdict meanings is understood.

Changes to test meaning, expected outcomes, or evidence interpretation require project-owner approval and mandatory independent review when security-sensitive.

## 12. Reporting requirements

A report must identify the contract, runtime, version, effective configuration, environment, baseline, sandboxed execution, evidence, and limitations. It must distinguish measured facts from interpretation.

A report must not generalize a result beyond the tested conditions. For example, a filesystem contract does not establish network isolation, and a result for one runtime version or configuration does not automatically apply to another.

## 13. Reconciliation required before approval

After repository access is available, inspect and record:

1. The existing contract schema and representative contracts.
2. The current attack/control representation.
3. Baseline execution and validity checks.
4. Host-side fixture and verifier implementation.
5. Existing verdict values, ordering, and failure handling.
6. Evidence schema, artifact paths, and report format.
7. Unit and integration tests for the full decision procedure.

Then revise this draft to match the implemented architecture where it is correct, and propose explicit changes where the implementation falls short. Do not silently alter verdict semantics or contract format to make the document appear consistent.
