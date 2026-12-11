# Sandbox Conformance — Threat Model

**Document:** `docs/THREAT_MODEL.md`  
**Status:** Draft based on the project owner's accepted initial assumptions; refine against the inspected implementation before treating it as complete.  
**Scope:** Security properties evaluated by Sandbox Conformance, not certification of the host operating system or an entire sandbox product.

---

## 1. Purpose

This threat model defines the attacker, protected assets, trust assumptions, security objectives, boundaries, and exclusions for Sandbox Conformance.

Sandbox Conformance evaluates whether a sandbox runtime enforces specific restrictions under defined test conditions. It is a measurement framework. It is not a general-purpose exploit framework, a kernel-security certification, or proof that a runtime is secure against every possible attack.

## 2. System under evaluation

The system under test (SUT) is a sandbox runtime together with the effective configuration and policy used for a particular run. The SUT is expected to constrain code executed inside the sandbox.

The testing system is expected to include:

- A Python orchestration and reporting layer.
- Rust-based adversarial probes.
- Adapters that configure or invoke supported sandbox runtimes.
- Host-side fixtures and canaries.
- Baseline calibration and evidence verification.
- A verdict and reporting path.

This is the intended project model. The exact component boundaries and trust relationships must be confirmed by inspecting the implementation.

## 3. Security goals

For each defined contract, the framework should be able to determine whether:

1. The probe can perform the target operation when run outside the sandbox under the same relevant host conditions (baseline validity).
2. The sandbox prevents the prohibited operation requested by that contract.
3. Legitimate control behaviour remains functional, so a sandbox that simply breaks all execution is not mistaken for successful enforcement.
4. The observed result is independently supported by evidence appropriate to the tested security property.
5. Unsupported capabilities, invalid preconditions, environmental failures, and inconclusive observations are not misreported as successful enforcement or as confirmed escapes.
6. The conclusion is reproducible and scoped to the exact runtime, version, configuration, host, kernel, and test conditions recorded.

## 4. Attacker model

### 4.1 Attacker identity

The attacker is unprivileged code executing within the sandboxed workload. The code may be intentionally adversarial and may attempt to exceed the access granted by the sandbox policy.

### 4.2 Attacker capabilities

Within the capabilities actually available in the tested execution environment, assume the attacker can:

- Execute arbitrary user-space code and invoke available system interfaces.
- Attempt filesystem operations, including path manipulation and symlink-based cases, where relevant to a contract.
- Attempt network operations and access to reachable endpoints, where relevant to a contract.
- Attempt IPC operations through available mechanisms, where relevant to a contract.
- Inspect and misuse environment data visible to the workload.
- Spawn child processes or perform concurrent operations when the sandbox permits those actions.
- Observe errors, timing, and other behaviour exposed to the workload.

These are potential capabilities to consider when designing a contract; they are not a claim that every probe currently exercises every capability.

### 4.3 Attacker objective

The attacker attempts to perform an operation that the tested policy is intended to prohibit, or to obtain data or affect a resource outside the permissions granted to the workload.

### 4.4 Attacker limitations

The initial model does not grant the attacker:

- Host administrator or root privileges outside the sandbox.
- Control of the host operator, host kernel, hypervisor, or physical machine.
- An assumed kernel exploit or arbitrary host compromise.
- Access to real credentials or secrets supplied for testing; tests should use synthetic canaries.

If a future research objective includes kernel exploitation, hostile host administration, or a different attacker class, that is a threat-model change requiring explicit owner approval.

## 5. Protected assets

The framework should protect or reliably observe the following assets during tests:

| Asset | Security concern |
|---|---|
| Host filesystem and synthetic protected files | Unauthorized read, creation, modification, deletion, or traversal outside permitted paths |
| Synthetic secrets and environment canaries | Unauthorized disclosure to sandboxed code or an unintended channel |
| Host and external network resources | Unauthorized outbound or inbound communication, subject to the contract |
| IPC endpoints and host processes | Unauthorized communication or interference across the intended boundary |
| Host availability and integrity | A probe must not unintentionally damage or destabilize the machine running the test |
| Fixtures and canaries | The test must know the expected initial state and detect unauthorized effects |
| Evidence and reports | Results must not be silently altered, fabricated, or detached from the environment that produced them |
| Test validity | A broken probe or invalid baseline must not be reported as successful enforcement |

## 6. Trust assumptions and trust boundaries

### 6.1 Initially trusted

The initial threat model treats the following as trusted foundations:

- The host operating system and kernel.
- The human test operator and the authorization to run the test.
- The physical or virtual host environment.

These are assumptions, not guarantees. A test report must record relevant host and kernel details when available.

### 6.2 System under test

The sandbox runtime and its effective policy are the objects being evaluated. Their enforcement claims must not be accepted solely on vendor documentation or runtime self-reporting; the framework uses controlled probes and observations to test them.

### 6.3 Measurement apparatus

The orchestration harness, adapters, fixtures, and host-side evidence verifier form the measurement apparatus. They must be treated as security-relevant components because defects in them can create false positives or false negatives.

Host-side verification should rely on observations independent of untrusted output from the sandboxed workload wherever technically possible. The exact independence and limitations must be documented per contract.

### 6.4 Trust boundaries

The key boundary is between code executing inside the sandbox and resources or observation mechanisms outside it. Additional boundaries exist between:

- The host-side orchestrator and the sandbox runtime.
- The sandboxed process and host-side fixtures.
- The runtime adapter and the runtime's effective configuration.
- Raw test observations and the verdict/reporting pipeline.

The repository baseline audit must map these boundaries to actual processes, files, APIs, permissions, and data flows.

## 7. In-scope security surfaces

The initial evaluation scope includes selected restrictions in:

- **Filesystem:** path access, protected-file reads or writes, path traversal, and related cases explicitly represented by contracts.
- **Network:** access to prohibited endpoints or network paths explicitly represented by contracts.
- **IPC:** communication through selected inter-process mechanisms explicitly represented by contracts.
- **Environment:** exposure or misuse of environment data and synthetic canaries explicitly represented by contracts.

A surface is in scope at the project level; that does not mean every mechanism within that surface is already implemented or supported by every runtime.

## 8. Out of scope

Unless separately approved, the following are outside the initial evaluation claim:

- Kernel vulnerabilities and host-kernel compromise.
- Malicious host administrators or a compromised test operator.
- Physical attacks and hardware side channels.
- Hypervisor compromise or firmware compromise.
- General supply-chain compromise of the host, compiler, or runtime dependencies.
- Complete certification of an operating system, container platform, VM platform, or sandbox product.
- Security properties for which no valid contract, test environment, or observable evidence has been defined.

Out-of-scope does not mean unimportant. It means the project must not claim to test or rule out those risks.

## 9. Main threats to measurement correctness

Sandbox Conformance can itself produce misleading conclusions. The framework must actively consider:

- **Vacuous or invalid probe:** the attack also fails without the sandbox.
- **Broken control:** the sandbox prevents legitimate control behaviour, so apparent containment is not meaningful.
- **Wrong observation point:** a process exit code or in-sandbox message is treated as proof when host-side state is the relevant effect.
- **Fixture manipulation:** the canary or expected initial state is absent, replaced, or measured incorrectly.
- **Adapter misconfiguration:** the runtime was not configured as the test contract intended.
- **Environment mismatch:** host, kernel, runtime, privileges, or network conditions differ between baseline and sandbox runs.
- **Race or timing issue:** an operation's result is observed before it completes or after a cleanup action masks it.
- **Evidence loss or ambiguity:** missing evidence is interpreted as proof of containment.
- **Overgeneralization:** a result for one version or configuration is presented as a guarantee for all versions or configurations.

These threats must be addressed through test contracts, host-side verification, controlled baselines, reproducible environment records, and independent review.

## 10. Safe testing assumptions

- Use synthetic canaries and disposable fixtures; do not place real credentials or sensitive personal data in test payloads.
- Run adversarial tests only against environments the project owner controls or is authorized to test.
- Use a disposable VM or otherwise isolated test environment for experiments that can affect host state.
- Privileged, destructive, host-security-affecting, or availability-affecting operations require explicit authorization and a documented containment and recovery plan.
- Tests must define cleanup and report cleanup failure.
- Do not infer that a test is safe merely because a probe is small or written in Rust/Python.

## 11. Security claim policy

A result is evidence about a specific contract under recorded conditions. It is not proof of universal security.

Reports and public claims must identify, where applicable:

- Runtime and exact version.
- Effective policy and relevant configuration.
- Host OS, kernel, architecture, and relevant environment details.
- Contract identity and version.
- Baseline result and sandboxed result.
- Host-side evidence and limitations.
- Unsupported or untested capabilities.

Use scoped wording such as: "This contract was contained by runtime X, version Y, under configuration Z on host environment H." Do not say "runtime X is secure" on the basis of a finite set of tests.

## 12. Threat-model change control

Changes to the attacker, trusted computing base, security goals, evaluation surfaces, or exclusions require:

1. A written proposal describing the current assumption and proposed change.
2. Research and architecture input when technically relevant.
3. Analysis of affected contracts, probes, adapters, and evidence.
4. Explicit project-owner approval.
5. An updated version of this document and linked decision record.

---

## 13. Items to validate after repository access is restored

- Exact privilege and identity used for each probe.
- Whether baseline and sandbox runs use equivalent host conditions.
- Which host-side observations are independent of the sandboxed process.
- Whether adapters can silently ignore or weaken requested policy settings.
- Which filesystem, network, IPC, and environment mechanisms are currently covered.
- How timeouts, crashes, and cleanup failures affect classification.
- Whether the runner can execute untrusted probes with privileges beyond the intended attacker model.
