# Human Responsibilities

## 1. Role and Purpose

### Role: Active Technical Lead and Project Investigator

The human participant directs the research, technical
and experimental development of Sandbox Conformance.

The human is an active participant in the engineering
process, not merely a coordinator between AI agents.

Responsibilities include:

- Identifying meaningful engineering problems and
  research questions.
- Developing an understanding of relevant Linux,
  operating-system and security concepts.
- Participating in technical investigations and
  selected practical experiments.
- Evaluating research findings and architectural
  proposals with AI assistance.
- Understanding significant implementation changes.
- Making informed decisions about project direction,
  security requirements and experimental methodology.
- Interpreting experimental evidence and approving
  project conclusions.

AI agents are responsible for providing specialist
research, architectural analysis, implementation,
testing and independent review capabilities.

The human is not expected to independently perform
every specialist engineering task or master every
technology before contributing.

However, significant technical decisions must be
understood sufficiently to evaluate their rationale,
trade-offs and consequences.

The guiding principle is:

The human actively participates in understanding,
investigating and directing the system, while AI
provides specialized capabilities that extend the
human's technical capacity.
## 2. Research and Problem Ownership

The human participant is responsible for directing the intellectual investigation of Sandbox Conformance.

The human actively participates in research rather than relying entirely on AI-generated research conclusions.

### 2.1 Research Direction

The human is responsible for:

- Identifying meaningful research questions.
- Understanding why a particular problem deserves investigation.
- Establishing research priorities.
- Questioning existing assumptions and commonly accepted approaches.
- Identifying potential gaps in existing technologies and research.
- Deciding which investigations are relevant to the project's objectives.

AI agents may suggest research directions, but the human retains ownership of research priorities.

### 2.2 Active Research Participation

The human is expected to:

- Read and understand research reports produced by AI agents.
- Examine relevant technical documentation and primary sources.
- Question research conclusions and request supporting evidence.
- Compare alternative technical explanations.
- Independently investigate important claims when necessary.
- Formulate hypotheses for significant research questions.
- Collaborate with AI agents to design controlled experiments.
- Participate in selected experiments and interpret their outcomes.

The human is not expected to independently conduct every literature search, perform every technical investigation or possess specialist knowledge before beginning an investigation.

### 2.3 Independent Thinking and Hypothesis Formation

For important research questions, the human should actively participate in:

1. Identifying the unknown or unresolved technical problem.
2. Formulating possible explanations.
3. Developing hypotheses.
4. Identifying competing explanations.
5. Designing experiments with AI assistance.
6. Examining observations and evidence.
7. Evaluating whether the results support or contradict the hypotheses.

AI agents are expected to challenge the human's hypotheses and identify alternative explanations rather than merely agreeing with proposed conclusions.

### 2.4 Research Integrity

The human is responsible for ensuring that project conclusions are supported by credible evidence.

AI-generated explanations, research summaries and recommendations must not automatically be treated as established facts.

The human must distinguish:

- Verified facts.
- Experimental observations.
- Research hypotheses.
- Interpretations.
- Unverified assumptions.

Research findings and their limitations must be documented accurately.

### 2.5 Division of Research Responsibilities

**Human-owned responsibilities:**

- Research direction and prioritization.
- Critical evaluation of important findings.
- Hypothesis formation for significant investigations.
- Participation in experiment design.
- Interpretation and acceptance of research conclusions.

**AI-assisted responsibilities:**

- Literature discovery and technical research.
- Examination of documentation and source code.
- Explanation of unfamiliar concepts.
- Identification of competing approaches.
- Hypothesis brainstorming and experimental design assistance.
- Organization and documentation of research findings.

The guiding principle is:

The human actively investigates, questions and develops independent technical judgment, while AI extends the human's research capabilities and provides specialist assistance.
## 3. Technical Learning and Understanding

The human participant is responsible for progressively developing the technical understanding and practical competence necessary to meaningfully contribute to Sandbox Conformance.

The project is also intended to serve as a practical learning environment for operating systems, Linux internals, systems programming and security engineering.

Learning should combine conceptual understanding with hands-on experimentation.

### 3.1 Conceptual Understanding

The human is expected to progressively understand the fundamental technologies and concepts relevant to the project.

These include:

- Operating-system architecture and process execution.
- Processes, threads and system calls.
- Filesystems, permissions and access control.
- TCP, UDP, sockets and network communication.
- Linux namespaces and resource isolation.
- Seccomp, Landlock and AppArmor.
- Sandbox architecture and security boundaries.
- Python-Rust integration.
- Experimental testing and evidence collection.

The human should be able to explain the purpose, basic working mechanisms, limitations and relevance of important technologies.

AI agents are responsible for teaching unfamiliar concepts, providing examples, explaining implementation details and identifying knowledge gaps.

The human is not expected to master every underlying technology before contributing to the project.

### 3.2 Practical Technical Competence

The human should progressively develop the ability to independently perform selected technical activities with AI assistance when necessary.

Examples include:

| Area | Expected practical competence |
|---|---|
| Linux | Navigate the terminal and inspect system information |
| Processes | Examine running processes and their properties |
| Filesystems | Inspect permissions and reproduce access-denial scenarios |
| Networking | Conduct basic TCP and UDP experiments using Python |
| Isolation | Inspect Linux namespaces and sandbox configurations |
| Python | Read, understand, debug and modify orchestration code |
| Rust | Understand important probe implementations and make small modifications with guidance |
| Testing | Execute tests, inspect failures and reproduce reported defects |

The human should be capable of conducting basic investigations and reproducing important technical behaviours without requiring an AI agent to perform every action.

However, independently implementing every production component is not a requirement.

### 3.3 Learning Through Engineering Problems

Technical learning should be connected to actual project requirements and engineering tasks.

For example, when investigating filesystem isolation, the learning process may involve:

1. Understanding Linux filesystem permissions.
2. Learning how processes access files.
3. Experimenting with permitted and denied file operations.
4. Understanding how sandbox restrictions affect those operations.
5. Examining how the Rust probe records the results.
6. Evaluating how the Python verdict engine interprets the observations.

AI agents should explain relevant concepts before or during implementation rather than simply providing code without sufficient technical context.

### 3.4 Independent Technical Judgment

The human should progressively develop the ability to:

- Recognize questionable technical explanations.
- Identify missing assumptions.
- Ask meaningful engineering questions.
- Understand significant implementation changes.
- Reproduce reported bugs and unexpected behaviour.
- Evaluate whether experimental evidence supports a conclusion.
- Distinguish technically valid solutions from superficially working implementations.

The human is not expected to know every answer independently but should progressively become capable of investigating unfamiliar problems.

### 3.5 What the Human Is Not Expected to Master Independently

The human is not required to:

- Become an expert Rust developer before contributing.
- Independently master Linux kernel internals.
- Implement every operating-system security mechanism.
- Write all production code.
- Perform complicated kernel-level debugging without assistance.
- Memorize system calls, kernel structures or implementation-specific details.
- Become a specialist in every technology integrated into the project.

These activities may be delegated to specialist AI agents, with appropriate human understanding and verification of significant outcomes.

### 3.6 Division of Learning Responsibilities

**Human-owned responsibilities:**

- Develop conceptual understanding of relevant technologies.
- Practise selected technical activities independently.
- Participate in hands-on investigations.
- Understand significant implementation changes.
- Develop the ability to question and evaluate technical explanations.
- Progressively improve independent engineering judgment.

**AI-assisted responsibilities:**

- Teach unfamiliar technical concepts.
- Provide guided practical exercises.
- Explain source code and system behaviour.
- Identify relevant learning resources.
- Assist with debugging and reproduction.
- Identify knowledge gaps.
- Explain the technical implications of implementation decisions.

### 3.7 Learning Philosophy

Learning should follow the principle:

**Understand → Experiment → Participate → Evaluate.**

The human should develop both theoretical understanding and practical competence in technologies relevant to the project.

AI extends the human's technical capabilities through teaching, guided experimentation and specialist assistance.

The objective is not to make the human independently perform every engineering task, but to develop sufficient technical competence to participate meaningfully in the investigation, understand the system being built and evaluate its correctness.
## 4. Security and Engineering Decision-Making

The human participant is responsible for exercising informed judgment over significant security, architectural and engineering decisions.

The human is not expected to independently possess the specialist expertise required to solve every technical problem or determine the optimal implementation.

AI agents provide specialist analysis, alternative solutions, technical evidence and recommendations. The human evaluates these contributions and makes decisions within their authority.

### 4.1 Informed Decision-Making

The human is expected to:

- Understand the problem being addressed.
- Understand the purpose of the proposed solution.
- Examine important alternatives and their trade-offs.
- Ask questions when technical explanations are unclear.
- Understand significant risks and potential consequences.
- Evaluate whether the proposal satisfies the project's objectives.
- Approve, reject or request further investigation.

The human must not approve significant decisions solely because an AI agent recommends them.

### 4.2 Security Decision-Making

The human retains authority over:

- The project's security objectives.
- Threat model and assumptions.
- Security test contracts.
- Meaning and evidentiary requirements of verdicts.
- Acceptance of identified security risks.
- Scope of security claims made by the project.

Research and Security Reviewer agents provide specialist analysis and challenge proposed decisions.

### 4.3 Architectural Decision-Making

The human participates in significant architectural discussions and retains approval authority over decisions that materially affect:

- System architecture.
- Component responsibilities and boundaries.
- Communication interfaces.
- Security-sensitive execution flows.
- Major dependencies.
- Long-term extensibility and maintainability.

The Architecture Agent is responsible for producing technically justified alternatives and explaining their consequences.

The human is not expected to independently design or validate every architectural detail.

### 4.4 Engineering Trade-offs

When competing solutions exist, the human evaluates them against:

- Project objectives.
- Security requirements.
- Correctness.
- Complexity.
- Reliability.
- Maintainability.
- Available development resources.

The human may delegate detailed technical evaluation to specialist agents while retaining responsibility for understanding and approving the resulting trade-offs.

### 4.5 Handling Uncertainty and Disagreement

When AI agents disagree or technical evidence is insufficient, the human must not simply choose the most convincing explanation.

Instead, the human may:

- Request further research.
- Ask for alternative designs.
- Require independent technical review.
- Request a reproducible experiment.
- Defer the decision until sufficient evidence becomes available.

For security-sensitive decisions, uncertainty must be explicitly documented rather than concealed.

### 4.6 Delegation Boundaries

The human is not required to:

- Independently design every system component.
- Personally identify every possible implementation defect.
- Outperform specialist AI agents in every technical discipline.
- Independently conduct exhaustive security audits.
- Approve every routine implementation detail.

Routine engineering decisions may be delegated within approved requirements and architectural boundaries.

### 4.7 Accountability

The human retains final authority over significant project decisions, acceptance of known risks and publication of security claims.

AI-generated recommendations do not automatically constitute approved engineering decisions.

The guiding principle is:

The human makes informed decisions using their own reasoning, supported by specialist AI analysis, independent review and experimental evidence. Specialist technical expertise may be delegated without surrendering decision authority.
## 5. Experimental Evaluation and Interpretation

The human participant is actively involved in evaluating the experiments conducted by Sandbox Conformance.

The objective is to ensure that experimental results are meaningful, reproducible and correctly interpreted.

### 5.1 Experiment Design Participation

The human is expected to participate in designing important experiments.

Responsibilities include:

- Understanding what each experiment intends to establish.
- Identifying the expected behaviour.
- Questioning experimental assumptions.
- Understanding the role of control and baseline executions.
- Evaluating whether the proposed methodology can produce meaningful evidence.
- Collaborating with AI agents to identify alternative explanations and possible failure conditions.

AI agents may design detailed experimental procedures, but the human participates in evaluating their validity.

### 5.2 Practical Experimentation

The human should personally execute selected experiments in the development environment.

Examples include:

- Running sandboxed and unsandboxed probes.
- Inspecting Linux processes and namespaces.
- Examining filesystem access-denial behaviour.
- Observing TCP and UDP communication.
- Reproducing reported implementation defects.
- Running selected integration tests.
- Examining generated experiment reports.

The human is not expected to execute every experiment manually.

AI agents and automated systems may conduct repetitive and large-scale testing, provided the experiments are authorized and their results are verifiable.

### 5.3 Evidence Evaluation

The human is responsible for understanding the evidence supporting important experimental conclusions.

This includes:

- Examining probe observations.
- Inspecting host-side evidence.
- Understanding execution errors and failure conditions.
- Distinguishing successful enforcement from unrelated operation failures.
- Identifying missing or ambiguous evidence.
- Questioning conclusions that exceed what the experiment establishes.

An operation failing does not automatically demonstrate security enforcement.

### 5.4 Interpretation of Results

The human participates in interpreting experimental results with assistance from Research and Security Reviewer agents.

Responsibilities include:

- Comparing observations against approved test contracts.
- Understanding what each verdict establishes.
- Examining unexpected outcomes.
- Considering alternative explanations.
- Identifying limitations in the experimental methodology.
- Approving conclusions supported by sufficient evidence.

Experimental observations, interpretations and established conclusions must remain distinguishable.

### 5.5 Reproducibility and Experimental Integrity

The human is responsible for ensuring that important experiments are reproducible and conducted under documented conditions.

This includes understanding:

- The sandbox runtime and version.
- The host operating system and kernel.
- The applied security policy.
- The probe and configuration used.
- The experimental procedure.
- The collected evidence.
- The limitations affecting the results.

AI agents are responsible for helping automate evidence collection, execution and reporting.

### 5.6 Safety and Experiment Authorization

The human retains authority over experiments involving:

- Elevated privileges.
- Host networking changes.
- Destructive filesystem operations.
- Changes to security configurations.
- Operations outside the designated experimental environment.

Experiments must remain within the project's approved threat model and authorized environment.

### 5.7 Division of Responsibilities

**Human-owned responsibilities:**

- Participate in important experiment design decisions.
- Execute selected practical experiments.
- Understand and examine important evidence.
- Evaluate experimental validity.
- Interpret significant findings.
- Approve research conclusions and their limitations.

**AI-assisted responsibilities:**

- Develop experimental procedures.
- Implement probes and testing utilities.
- Automate repetitive experiments.
- Collect and organize observations.
- Investigate unexpected behaviour.
- Analyze results and identify alternative explanations.

The guiding principle is:

The human actively participates in the scientific and technical evaluation of Sandbox Conformance, while AI and automated systems provide the specialist implementation, execution and analysis capabilities required to conduct experiments efficiently.
## 6. AI Collaboration and Delegation

The human participant coordinates the collaboration between specialized AI agents while retaining responsibility for project direction and consequential decisions.

The coordination model combines artifact-driven collaboration with direct human intervention when required.

### 6.1 Artifact-Driven Coordination

For routine engineering activities, AI agents communicate through structured project artifacts rather than relying on informal conversational handoffs.

Examples include:

- Research reports.
- Architecture proposals.
- Architecture Decision Records.
- Implementation reports.
- Independent review reports.
- Test results and experimental evidence.

These artifacts must be stored in the appropriate repository locations and follow the project's approved requirements.

The human is responsible for ensuring that important project decisions and accepted findings are reflected in the shared repository.

### 6.2 Direct Human Coordination

The human actively coordinates agents when:

- Beginning a major research investigation.
- Resolving disagreements between agents.
- Evaluating competing architectural proposals.
- Making significant security decisions.
- Changing project priorities or scope.
- Addressing unresolved technical uncertainties.
- Approving major engineering milestones.

The human must not be required to manually relay every routine message between agents.

### 6.3 Delegation and Task Assignment

The human is responsible for:

- Establishing task objectives.
- Providing relevant approved project documents.
- Assigning work to the appropriate specialist agent.
- Defining expected deliverables.
- Identifying restrictions and acceptance criteria.
- Reviewing significant outputs.

Agents may independently perform activities within their approved responsibilities and authority.

### 6.4 Agent Coordination and Disagreement

When agents disagree, the human evaluates the disagreement rather than automatically accepting either recommendation.

Depending on the issue, the human may request:

- Additional research.
- Independent technical analysis.
- Alternative architectural proposals.
- Reproducible experiments.
- Additional security review.

Disagreements involving factual or behavioural questions should be resolved through authoritative sources or experiments wherever possible.

### 6.5 Shared Project Context

The repository serves as the authoritative source of project requirements, approved decisions and implementation status.

The human is responsible for ensuring that:

- Approved documents remain accessible.
- Important decisions are recorded.
- Agents receive relevant and current context.
- Outdated proposals are not mistaken for approved designs.
- Project state is maintained across separate conversations.

Individual AI conversations are working environments, not authoritative sources of project truth.

### 6.6 Coordination Boundaries

The human is not expected to:

- Relay every conversational message between agents.
- Reconcile every minor technical disagreement.
- Personally manage routine implementation details.
- Continuously monitor all agent activities.
- Approve every intermediate document.
- Maintain duplicate project information across conversations.

The guiding principle is:

AI agents collaborate through structured project artifacts, while the human coordinates important investigations, resolves consequential disagreements and maintains the integrity of the overall engineering process.
## 7. Responsibilities Outside Human Scope

The human participant is not expected to independently perform every specialist activity required to develop Sandbox Conformance.

The project deliberately uses AI agents and automated systems to provide capabilities beyond the human participant's current technical expertise.

### 7.1 Specialist Implementation

The human is not required to:

- Personally write most production Python and Rust code.
- Independently implement every system component.
- Master every programming language or development tool.
- Perform routine refactoring and code maintenance.
- Independently debug every implementation defect.

These responsibilities are primarily delegated to the Implementation Agent.

### 7.2 Specialist Research

The human is not required to:

- Independently conduct every literature search.
- Examine every relevant research paper.
- Master every Linux subsystem.
- Independently investigate every competing technology.
- Produce specialist technical documentation without assistance.

These activities are primarily delegated to the Research Agent, with active human participation in important investigations.

### 7.3 Architectural Design

The human is not required to:

- Independently produce every architecture proposal.
- Design every component interface.
- Evaluate every possible implementation alternative.
- Resolve every low-level engineering trade-off independently.

These responsibilities are primarily delegated to the Architecture Agent.

The human remains involved in evaluating and approving consequential decisions.

### 7.4 Independent Security Review

The human is not required to:

- Conduct exhaustive source-code security audits.
- Independently discover every potential vulnerability.
- Perform every specialist security analysis.
- Independently validate every implementation detail.

These responsibilities are delegated primarily to the Independent Security Reviewer and supported by automated validation.

The human evaluates significant findings and determines their disposition.

### 7.5 Routine Experimental Execution

The human is not required to:

- Manually execute every test case.
- Perform every repetitive experiment.
- Collect every log and measurement manually.
- Independently perform large-scale test execution.
- Manually generate every report.

These responsibilities are delegated to AI agents and automated testing systems.

The human participates in selected experiments and evaluates important evidence.

### 7.6 Administrative Coordination

The human is not required to:

- Manually relay every message between agents.
- Continuously supervise routine agent activities.
- Perform repetitive documentation maintenance.
- Approve every minor implementation decision.
- Maintain duplicate information across separate conversations.

Agents coordinate through structured project artifacts and approved workflows.

### 7.7 Continuing Accountability

Delegating specialist execution does not mean abandoning responsibility for project outcomes.

The human retains responsibility for understanding significant results, evaluating consequential decisions and accepting the work within the established approval process.

AI agents are expected to provide sufficient explanations, evidence and documentation to make informed human oversight possible.

**Guiding principle:**

The human concentrates on research direction, technical understanding, engineering judgment and meaningful participation. Specialist execution, repetitive work and detailed technical analysis are delegated to AI agents and automated systems, subject to appropriate verification.
## 8. Human Acceptance and Accountability

The human participant retains final acceptance authority over significant project deliverables and releases.

### 8.1 Task Acceptance

The human is responsible for determining whether completed work satisfies its approved requirements and acceptance criteria.

Acceptance should consider:

- Correctness of the implementation.
- Results of relevant automated tests.
- Independent review findings.
- Experimental evidence.
- Known limitations and unresolved issues.
- Consistency with approved architecture and security contracts.

AI-generated implementation reports or reviewer approvals do not automatically constitute acceptance.

### 8.2 Risk Evaluation and Acceptance

The human evaluates unresolved risks with assistance from specialist agents.

Responsibilities include:

- Understanding the potential impact of identified issues.
- Considering remediation recommendations.
- Deciding whether work should be rejected, deferred or conditionally accepted.
- Documenting accepted risks and their rationale.

Critical security or correctness defects affecting the credibility of security verdicts must not be silently accepted.

### 8.3 Milestone Acceptance

The human determines whether project milestones have been satisfactorily completed.

Milestone completion must be based on predefined objectives, validation evidence and documented limitations rather than the volume of code produced.

### 8.4 Release Authorization

The human retains authority over:

- Approving releases.
- Approving public documentation of security capabilities.
- Approving benchmark conclusions.
- Approving research publications and technical claims.
- Deciding when a project version is sufficiently validated for its stated purpose.

Security claims must not exceed the evidence established by the implementation and experiments.

### 8.5 Accountability and Transparency

The human is responsible for ensuring that important decisions, accepted risks, experimental conclusions and release limitations are documented.

The human does not guarantee the absence of defects or vulnerabilities.

Instead, the responsibility is to ensure that the project follows a defensible engineering process and represents its verified capabilities honestly.

**Guiding principle:**

The human retains final acceptance and release authority, making decisions based on approved requirements, independent scrutiny and reproducible evidence rather than AI confidence or implementation volume.