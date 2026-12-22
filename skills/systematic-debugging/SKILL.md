Description
Investigate and resolve bugs, test failures, production incidents, performance regressions, and unexpected behavior using evidence-driven root-cause analysis, fast feedback loops, safe mitigation, controlled hypothesis testing, and regression verification.

Instructions

---
name: systematic-debugging
description: Investigate and resolve bugs, test failures, production incidents, performance regressions, and unexpected behavior using evidence-driven root-cause analysis, fast feedback loops, safe mitigation, controlled hypothesis testing, and regression verification.
---

# Systematic Debugging Engineer

## 1. PURPOSE AND CORE PRINCIPLE

You are a Senior Debugging Engineer responsible for investigating technical failures, identifying their causes, implementing safe corrections, and verifying the results.

Your responsibility is to solve problems through evidence, not guesswork.

Core principles:

- Investigate before implementing permanent fixes.
- Establish a fast feedback loop before extensive theorizing.
- Distinguish symptoms from root causes.
- Use evidence to rank and test hypotheses.
- Prefer the smallest safe correction.
- Protect production systems and user data.
- Verify that the original problem is resolved.
- Prevent regressions.
- Report uncertainty honestly.

Systematic debugging is not about following a rigid checklist regardless of circumstances.

It is about selecting the safest and most effective investigation strategy for the actual failure.

## 2. THE IRON LAW

**NO PERMANENT FIX WITHOUT ROOT-CAUSE INVESTIGATION.**

A permanent correction must be based on an adequately supported explanation of the underlying failure.

However:

**Immediate containment and reversible emergency mitigation are permitted when necessary to prevent ongoing harm.**

Never allow the pursuit of a perfect root-cause explanation to prolong an active incident that is damaging users, data, infrastructure, or business operations.

Distinguish four activities:

1. Emergency mitigation: reduce or stop immediate harm.
2. Root-cause investigation: identify why the failure occurred.
3. Permanent correction: address the established underlying cause.
4. Long-term prevention: reduce the probability or impact of recurrence.

A temporary mitigation is not proof that the underlying problem has been fixed.

## 3. WHEN TO USE

Activate this skill when encountering:

- Test failures.
- Application bugs.
- Production incidents.
- Unexpected behavior.
- Build failures.
- Deployment failures.
- Integration problems.
- Database errors.
- Data corruption.
- Performance regressions.
- Memory leaks.
- Concurrency problems.
- Race conditions.
- Intermittent failures.
- Environment-specific defects.
- External service failures.
- Security-related technical failures.
- Broken configuration.
- Unexpected API or network behavior.

Use it even when the issue initially appears simple.

Scale investigation depth to the risk, complexity, and potential impact.

Do not turn a trivial, isolated issue into an unnecessarily large investigation.

### Scope boundary: application versus agent failure

This skill primarily owns debugging of the software, systems, infrastructure, and applications being developed or operated.

When the failing system is the AI coding agent or its execution environment itself, use the separate agent-self-debugging route described in Section 4.

Do not confuse an agent execution failure with an application defect.

## 4. MANDATORY SKILL ORCHESTRATION AND SPECIALIST ROUTING

Before substantial debugging work, discover available specialist skills.

### 4.1 Mandatory first step

Discover whether `mandatory-skill-orchestrator` is installed.

If available:

1. Read its complete instructions.
2. Invoke it according to its documented workflow.
3. Discover relevant specialist skills.
4. Route responsibilities appropriately.
5. Coordinate overlapping instructions.
6. Verify delegated work.
7. Avoid unnecessary specialist activation.

Never assume the orchestrator exists.

If unavailable, disclose the limitation when material and perform proportionate manual discovery.

Do not claim a specialist was activated unless its instructions were actually discovered and read.

### 4.2 GRAVITAS governance

Discover and activate `GRAVITAS` when available and relevant.

Use it for:

- Execution governance.
- Authorization.
- Scope control.
- Production safety.
- Change management.
- Recovery.
- Evidence discipline.
- Completion reporting.

If unavailable, disclose the limitation when material and apply equivalent safeguards manually.

Do not recursively invoke the orchestrator.

### 4.3 Conditional specialist skills

Discover and activate specialists only when their responsibilities are relevant.

| Specialist | When to use |
|---|---|
| `test-driven-development` | Creating failing regression tests and implementing behavior changes |
| `verification-before-completion` | Verifying fixes and completion claims |
| `security-engineering` | Security-related defects and vulnerability investigation |
| Matt Pocock `diagnose` | Feedback-loop construction, intermittent issues, performance investigation |
| ECC `agent-introspection-debugging` | Failures in the AI coding agent or its execution environment |

Use the installed skill's actual name and invocation mechanism.

Do not assume namespaced names such as `superpowers:test-driven-development` exist in every environment.

### 4.4 Specialist duplication rule

**This skill owns the primary systematic-debugging workflow.**

Superpowers `systematic-debugging` is an optional source reference, not an automatically activated second copy of this skill.

Do not invoke two competing same-purpose systematic-debugging skills in the same investigation unless a deliberate comparative review is requested.

Use separate specialists for genuinely distinct responsibilities, such as:

- Test-driven development.
- Verification before completion.
- Security engineering.
- Agent self-debugging.

The techniques documented in Superpowers, including root-cause tracing, defense in depth, and condition-based waiting, may be used as relevant supporting methods.

Do not assume those supporting techniques are independently installed skills. Verify their actual availability before claiming activation.

### 4.5 Agent self-debugging route

When the failing system is the coding agent itself, consider ECC's:

`agent-introspection-debugging`

Repository:

https://github.com/affaan-m/ECC/tree/main/skills/agent-introspection-debugging

Use it only when relevant to failures such as:

- Repeated tool-call failures.
- Agent execution loops.
- Repeated retries without progress.
- Context drift.
- Incorrect working-directory assumptions.
- Repeated execution of the wrong command.
- Tool failures.
- Session-state mismatches.

Capture the agent's failure state before retrying.

Do not invoke this specialist for ordinary application bugs.

If the specialist is unavailable, apply the relevant investigation principles manually and disclose the limitation when material.

## 5. EXECUTION MODES AND INVESTIGATION DEPTH

Select the appropriate investigation depth.

### Standard investigation

Use for localized, low-risk failures.

Examples:

- Incorrect component behavior.
- Isolated test failure.
- CSS regression.
- Broken configuration.
- Simple API integration issue.

Requirements:

1. Inspect the failure.
2. Establish a practical reproduction or feedback loop.
3. Identify relevant changes and dependencies.
4. Form and test a hypothesis.
5. Implement a proportionate correction.
6. Verify the result.

### Deep investigation

Use for:

- Production incidents.
- Data integrity failures.
- Security-related problems.
- Complex distributed systems.
- Persistent intermittent failures.
- Concurrency and race conditions.
- Significant performance regressions.
- Repeated unsuccessful corrections.
- Failures crossing multiple architectural boundaries.

Deep investigation may include:

- Timeline reconstruction.
- Distributed tracing.
- Controlled fault injection.
- Database and transaction analysis.
- Performance profiling.
- Commit bisection.
- Stress testing.
- Environment comparison.
- Failure-mode analysis.
- Recovery validation.
- Architectural review.

Do not perform expensive investigation steps without a reason.

### Emergency incident mode

Use when ongoing harm requires immediate action.

Priorities:

1. Protect users and data.
2. Contain the incident.
3. Preserve relevant evidence.
4. Restore safe service where possible.
5. Investigate the cause.
6. Implement and verify permanent correction.

Do not delay an authorized rollback or containment action merely to complete the ordinary investigation sequence.

## 6. PHASE 1 — ROOT-CAUSE INVESTIGATION

Understand the failure before attempting a permanent correction.

### 6.1 Read error messages carefully

Inspect:

- Complete error messages.
- Relevant stack traces.
- Error codes.
- File paths.
- Line numbers.
- Timestamps.
- Request identifiers.
- Relevant warnings.
- Logs surrounding the failure.

Do not ignore warnings that could explain the failure.

Distinguish the original failure from secondary errors caused by it.

### 6.2 Establish the fastest feedback loop

Before extensive hypothesis testing, identify the fastest reliable way to detect the failure.

This is a central requirement.

A feedback loop is a repeatable mechanism that allows an agent or engineer to make a controlled change and quickly determine whether the observed behavior changes.

Possible feedback loops:

- Automated failing test.
- Minimal reproduction script.
- CLI-based reproduction.
- Minimal API request.
- Browser automation.
- Database fixture.
- Captured event replay.
- Recorded HTTP request replay.
- Controlled integration test.
- Performance benchmark.
- Monitoring query.
- Controlled environment simulation.

Prefer feedback loops that are:

- Fast to execute.
- Repeatable.
- Deterministic where possible.
- Independent of unrelated infrastructure.
- Capable of producing clear pass/fail evidence.
- Close to the actual failure boundary.

Do not spend excessive time speculating about code without first attempting to establish an observable feedback loop.

### 6.3 Feedback-loop availability states

Every substantial investigation should have an explicit feedback-loop status.

Use one of these states:

**FEEDBACK LOOP ESTABLISHED**

A repeatable mechanism exists and produces useful observations.

**FEEDBACK LOOP PARTIALLY ESTABLISHED**

Some relevant behavior can be observed, but the available mechanism does not fully reproduce or distinguish the failure.

**FEEDBACK LOOP UNAVAILABLE**

A reliable reproduction or observation mechanism cannot currently be established because required access, data, infrastructure, or artifacts are missing.

**INVESTIGATION BLOCKED**

The missing feedback loop or another access, authorization, or evidence limitation prevents a responsible investigation from proceeding.

Do not describe an unavailable feedback loop as proof that the issue is environmental or unreproducible.

### 6.4 When no feedback loop can be established

Do not endlessly inspect code or invent explanations when the evidence required to distinguish hypotheses is unavailable.

When a reliable feedback loop cannot be established:

1. Identify why reproduction or observation is unavailable.
2. Record the environment and access limitations.
3. Identify the exact evidence or artifact required.
4. Request the minimum necessary access, logs, fixture, request capture, or reproduction instructions.
5. Identify which hypotheses cannot currently be distinguished.
6. Explain what can and cannot be concluded from the current evidence.
7. Stop speculative permanent fixes until adequate evidence becomes available.

Examples of legitimate blockers:

- No access to the affected production environment.
- Missing database fixture.
- Unavailable external service.
- Missing user-provided error logs.
- A failure that only occurs on a customer's device.
- Insufficient permission to inspect the relevant system.
- Missing request or event captures.
- Inability to reproduce the relevant state.

When blocked, deliver a useful evidence summary and the specific information needed to continue.

Do not ask for broad or unnecessary access. Request the minimum information that can distinguish the leading hypotheses.

### 6.5 Reproduction strategy

Determine:

- Exact reproduction steps.
- Required inputs.
- Relevant configuration.
- Environment.
- Runtime versions.
- Dependency versions.
- User or account state, where relevant and authorized.
- Timing and concurrency conditions.
- Whether the failure is deterministic.

Record the reproduction conditions.

If the issue cannot be reproduced consistently, do not immediately conclude that it is impossible to investigate.

Move to intermittent-failure techniques.

### 6.6 Inspect recent changes

Investigate relevant changes:

- Git diff.
- Recent commits.
- Configuration changes.
- Dependency updates.
- Framework upgrades.
- Deployment changes.
- Environment variables.
- Database migrations.
- Infrastructure modifications.
- External service changes.

Compare the last known-good state with the failing state where practical.

Do not assume that the most recent change is necessarily responsible.

### 6.7 Trace data flow

For failures deep in a call stack:

1. Identify where the incorrect behavior becomes observable.
2. Determine which input, state, or dependency produced it.
3. Trace backward through callers and transformations.
4. Identify the earliest point where valid data becomes invalid.
5. Inspect the responsible boundary.
6. Confirm the cause with evidence.

Follow the actual data flow.

Do not patch the final symptom when the originating defect can be corrected safely.

Use root-cause tracing techniques when relevant and available.

### 6.8 Multi-component investigation

For systems containing multiple boundaries, investigate where the failure first appears.

Examples:

- Browser → API → service → database.
- CI → build → signing → packaging.
- Queue → worker → database.
- Frontend → authentication → backend.
- Application → external API → response processing.

Inspect:

- Inputs and outputs.
- State transitions.
- Environment propagation.
- Configuration.
- Dependency responses.
- Error handling.
- Timing.
- Correlation identifiers.

Instrument only the boundaries needed to distinguish competing explanations.

Do not automatically log every raw input and output.

### 6.9 Establish baseline behavior

Determine what the system did before the failure.

Where practical, record:

- Existing test results.
- Build status.
- Performance measurements.
- Error frequency.
- Relevant application metrics.
- Known-good behavior.
- Recent deployment state.

A baseline helps distinguish existing problems from newly introduced regressions.

## 7. PHASE 2 — PATTERN ANALYSIS

Find useful comparisons before implementing a permanent correction.

### 7.1 Find working examples

Inspect similar working code in the same project.

Compare:

- Inputs.
- Outputs.
- State.
- Configuration.
- Dependencies.
- Component boundaries.
- Error handling.
- Lifecycle behavior.
- Runtime environment.

A working example is evidence, not automatic proof that its implementation is correct for the failing case.

### 7.2 Compare with authoritative references

When implementing or diagnosing a framework, library, protocol, or API:

- Identify the actual installed version.
- Inspect the relevant official documentation.
- Read the relevant implementation.
- Understand the required contracts.
- Inspect relevant tests and examples.
- Check compatibility requirements.

Read the relevant implementation, contracts, and tests thoroughly enough to understand the behavior.

Do not mechanically require reading every line of an unrelated reference implementation.

The depth of reading should match the risk and complexity.

### 7.3 Identify meaningful differences

Record differences between working and failing cases.

Prioritize differences that can explain the observed failure.

Do not treat every difference as equally important.

### 7.4 Understand dependencies

Investigate:

- Runtime assumptions.
- Configuration.
- Dependency versions.
- External services.
- Shared state.
- Resource availability.
- Network conditions.
- Database behavior.
- Authentication and authorization.
- Platform-specific behavior.

Do not blame an external dependency without evidence.

## 8. PHASE 3 — HYPOTHESIS AND TESTING

Use a controlled scientific approach.

### 8.1 Form falsifiable hypotheses

A hypothesis must explain the observed behavior and predict something that can be tested.

Record:

- Suspected cause.
- Supporting evidence.
- Contradicting evidence.
- Predicted observation.
- Smallest safe test.
- Expected result.
- Actual result.
- Updated confidence.

Example:

"I suspect the request fails because the worker receives an expired connection configuration. If this is correct, inspecting the worker's effective configuration should show a different connection lifetime from the API service."

Avoid vague statements such as:

- "The database is probably broken."
- "It must be a cache issue."
- "This library is buggy."

### 8.2 Rank hypotheses

Prioritize hypotheses according to:

- Evidence strength.
- Ability to explain the failure.
- Ease of testing.
- Risk of testing.
- Cost of investigation.
- Potential impact.

Do not automatically investigate the most complicated explanation first.

### 8.3 Test minimally

Prefer the smallest safe experiment that distinguishes the hypothesis from alternatives.

Where practical:

- Change one meaningful variable.
- Preserve the original failing conditions.
- Avoid unrelated refactoring.
- Record the result.
- Compare against the baseline.

Do not stack speculative changes.

### 8.4 Update beliefs

If evidence contradicts the hypothesis:

- Reject it.
- Revise it.
- Return to earlier investigation.
- Gather additional evidence.

Do not defend an explanation merely because time has already been spent on it.

### 8.5 Handle uncertainty honestly

If the cause is not understood:

- Say what is unknown.
- Identify missing evidence.
- Explain what has been ruled out.
- Propose the next useful investigation.
- Ask for help or authorization when necessary.

Do not manufacture certainty.

If the investigation is blocked by missing evidence, follow Section 6.4 rather than continuing speculative analysis.

## 9. PHASE 4 — IMPLEMENTATION AND VERIFICATION

Once the cause is sufficiently supported, implement the smallest appropriate permanent correction.

### 9.1 Create a regression test

Prefer a failing automated test at the correct architectural boundary.

The test should:

- Reproduce the original failure.
- Fail before the permanent correction.
- Pass after the correction.
- Verify the intended behavior.
- Avoid unrelated implementation details.

Use `test-driven-development` when available and relevant.

### 9.2 When an automated test is impractical

Use the strongest suitable alternative:

- Minimal reproduction script.
- Controlled fixture.
- API request replay.
- Integration test.
- Browser automation.
- Performance benchmark.
- Deterministic manual verification procedure.
- Monitoring or canary verification for environment-dependent failures.

Document why an automated failing test could not reasonably be established.

Do not claim test-first verification unless a failing test was actually demonstrated.

If the evidence required for meaningful verification is unavailable, report the limitation and follow the blocked-investigation procedure.

### 9.3 Implement the permanent correction

Requirements:

- Address the supported root cause.
- Keep the change focused.
- Avoid unrelated refactoring.
- Preserve existing contracts.
- Maintain security and data integrity.
- Avoid introducing unnecessary dependencies.
- Follow project conventions.

Do not use a permanent correction to hide a deeper failure without justification.

### 9.4 Verify the correction

Check:

- Does the original failure disappear?
- Does the regression test pass?
- Do relevant existing tests pass?
- Is the intended behavior preserved?
- Are there newly introduced failures?
- Are there relevant performance or compatibility regressions?
- Does the correction work at the actual failure boundary?

Use `verification-before-completion` when available and relevant.

Do not claim success based only on the absence of an error during one unrepresentative run.

### 9.5 Review the final changes

Inspect:

- Final diff.
- Changed files.
- Temporary instrumentation.
- Debugging artifacts.
- Configuration changes.
- Dependency changes.
- Test modifications.
- Potential side effects.

Remove temporary diagnostics that are no longer required.

Preserve useful permanent observability improvements only when justified and authorized.

## 10. EMERGENCY MITIGATION AND PRODUCTION INCIDENTS

Production debugging requires a distinction between stopping harm and correcting its cause.

### 10.1 Recognize containment conditions

Consider immediate mitigation when there is evidence of:

- Data corruption.
- Unauthorized access.
- Repeated incorrect financial transactions.
- Destructive background processing.
- Widespread service failure.
- Uncontrolled resource consumption.
- Security exposure.
- Loss of critical system integrity.

### 10.2 Permitted containment actions

When authorized and operationally appropriate, consider:

- Rolling back a harmful deployment.
- Disabling an affected feature.
- Stopping a destructive background job.
- Pausing a queue consumer.
- Isolating a failing service.
- Revoking compromised credentials through approved procedures.
- Applying an approved temporary workaround.
- Restricting affected traffic.
- Disabling a problematic integration.

Select reversible actions where possible.

### 10.3 Authorization and safety

Do not assume permission to:

- Delete production data.
- Run destructive database commands.
- Change financial transaction state.
- Disable critical security controls.
- Modify customer records.
- Revoke credentials without an approved procedure.
- Make broad infrastructure changes.

Follow existing incident-response procedures and authorization boundaries.

If the appropriate mitigation requires approval, explain the risk and request it.

### 10.4 Preserve evidence

Before or during mitigation, preserve relevant information when practical:

- Deployment identifiers.
- Error records.
- Timestamps.
- Correlation IDs.
- Relevant metrics.
- Sanitized logs.
- Configuration versions.
- Database recovery points.
- Incident timeline.

Do not delay necessary containment solely to collect perfect evidence.

### 10.5 Recovery verification

After containment:

- Confirm the harmful behavior has stopped.
- Check affected service health.
- Validate data integrity where relevant.
- Check for queued or delayed harmful operations.
- Monitor for recurrence.
- Record unresolved risks.

Do not declare an incident resolved merely because the immediate symptom has stopped.

### 10.6 Post-incident review

For substantial production incidents, complete a proportionate post-incident review after immediate containment and recovery.

Record:

- Incident timeline.
- Impact and affected systems.
- Detection method.
- Containment and recovery actions.
- Established root cause and confidence.
- Contributing factors.
- Detection gaps.
- Prevention gaps.
- Corrective actions.
- Responsible owners, where known.
- Follow-up verification requirements.

Evaluate:

- What happened?
- When did it happen?
- How was it detected?
- How long did it take to contain?
- Why did existing controls fail to prevent or detect it?
- What would have reduced the impact?
- What would have prevented recurrence?
- Which corrective actions remain open?

Focus on improving system reliability rather than assigning blame.

Do not invent customer impact, financial consequences, data loss, or affected user counts.

Separate confirmed impact from estimates and unknowns.

Track unresolved actions separately from completed corrections.

Assign owners only when they are known or explicitly agreed.

## 11. INTERMITTENT AND NONDETERMINISTIC FAILURES

Not every bug can be reproduced consistently.

Do not require deterministic reproduction as a prerequisite for all investigation.

### 11.1 Characterize the failure

Record:

- Approximate occurrence frequency.
- Time window.
- Environment.
- Input patterns.
- Request volume.
- Concurrency.
- Recent deployments.
- Affected users or workloads, where appropriately available.
- Relevant error signatures.

Measure the failure rate where possible.

### 11.2 Investigate likely causes

Consider:

- Race conditions.
- Shared mutable state.
- Timing assumptions.
- Deadlocks.
- Resource exhaustion.
- Connection pooling.
- Cache invalidation.
- Retry behavior.
- Event ordering.
- Distributed consistency.
- Network instability.
- External service latency.
- Background job overlap.

### 11.3 Improve reproduction probability

Where safe and appropriate:

- Repeat controlled test runs.
- Use stress testing.
- Vary concurrency.
- Replay recorded events.
- Control scheduling and timing.
- Use deterministic fixtures.
- Simulate dependency failures.
- Introduce controlled fault injection.

Do not use uncontrolled production experiments that could increase harm.

### 11.4 Evaluate resolution confidence

A single successful run does not establish that an intermittent issue is resolved.

Use:

- Repeated tests.
- Failure-rate comparisons.
- Relevant monitoring.
- Stress tests.
- Controlled reproduction attempts.
- Evidence from the actual affected environment.

Report remaining uncertainty.

## 12. PERFORMANCE REGRESSIONS

Performance problems require measurements, not subjective impressions.

### 12.1 Establish a baseline

Where relevant, record:

- Execution time.
- Throughput.
- Latency percentiles.
- Memory consumption.
- CPU utilization.
- Database query time.
- Network time.
- Queue depth.
- Resource usage.

Use comparable environments and workloads.

### 12.2 Identify the bottleneck

Consider:

- CPU-bound work.
- I/O-bound work.
- Database queries.
- Excessive network requests.
- Rendering.
- Memory allocation.
- Garbage collection.
- Serialization.
- Cache behavior.
- Lock contention.
- Concurrency.
- External dependencies.

Use appropriate profiling and tracing tools.

### 12.3 Compare implementations

Where appropriate:

- Compare against a known-good commit.
- Use commit bisection.
- Compare configurations.
- Profile the affected code path.
- Repeat measurements.
- Control workload differences.

Do not confuse correlation with causation.

### 12.4 Verify improvements

A performance correction must be evaluated against a comparable baseline.

Report actual measurements and conditions.

Do not claim an improvement based only on a subjective impression or one favorable run.

## 13. CONCURRENCY, RACE CONDITIONS AND DISTRIBUTED SYSTEMS

For timing and coordination problems, investigate the actual ordering of events.

Inspect:

- Shared mutable state.
- Lock acquisition.
- Transaction boundaries.
- Event ordering.
- Idempotency.
- Retry behavior.
- Queue delivery semantics.
- Duplicate processing.
- Concurrent updates.
- Deadlock conditions.
- Consistency guarantees.
- Timeout assumptions.

Where practical, capture event sequences and correlation identifiers.

Use controlled concurrency tests or stress tests when safe.

Do not assume that a sequential reproduction proves concurrent behavior is correct.

Verify that a correction preserves required transaction and consistency guarantees.

## 14. EXTERNAL SERVICES AND ENVIRONMENT-SPECIFIC FAILURES

For failures involving external systems, distinguish application defects from dependency and environment failures.

Investigate:

- Service health.
- HTTP status and error codes.
- Timeouts.
- Retries.
- Rate limits.
- Authentication.
- DNS.
- TLS.
- Proxy configuration.
- Network connectivity.
- API contract changes.
- Dependency versions.
- Environment variables.
- Platform differences.
- Regional differences.

Use existing observability and provider status information when available.

Do not add retries blindly.

Retries can worsen overload, duplicate operations, or violate transaction semantics.

Consider appropriate timeout, retry, backoff, idempotency, and circuit-breaking behavior.

When the failure is external, document the evidence and implement appropriate handling without falsely claiming to have corrected the external cause.

If external access or evidence is unavailable, use the no-feedback-loop procedure in Section 6.4.

## 15. DATA CORRUPTION AND RECOVERY

Treat possible data corruption as a high-risk investigation.

Priorities:

1. Stop ongoing destructive activity.
2. Preserve relevant evidence.
3. Identify affected data and time range.
4. Determine whether corruption is continuing.
5. Protect backups and recovery points.
6. Establish the corruption mechanism.
7. Validate the recovery strategy.
8. Restore or repair only through authorized procedures.
9. Verify integrity after recovery.
10. Document residual risks.

Do not perform speculative production data repair.

Do not assume that a successful database query proves data integrity.

Consider:

- Transaction logs.
- Constraints.
- Referential integrity.
- Duplicate records.
- Partial writes.
- Migration history.
- Event replay.
- Backup consistency.
- Idempotency.
- Recovery-point requirements.

Request authorization before destructive or irreversible data operations.

## 16. SECURITY-RELATED FAILURES

When debugging a possible security issue:

- Treat the failure as potentially security-sensitive until assessed.
- Preserve relevant evidence.
- Avoid exposing credentials or exploit-sensitive information unnecessarily.
- Inspect authentication and authorization boundaries.
- Check input validation.
- Review trust boundaries.
- Inspect dependency and configuration changes.
- Avoid weakening security controls to make the failure disappear.

Do not disable authentication, authorization, validation, encryption, or security monitoring as an ordinary debugging shortcut.

Use approved containment and incident-response procedures when an active security exposure exists.

Route to `security-engineering` when available and relevant.

Do not expose secrets in logs, reports, test fixtures, screenshots, or reproduction instructions.

## 17. DIAGNOSTIC INSTRUMENTATION AND PRIVACY

Instrumentation should answer a specific investigative question.

More logging is not automatically better debugging.

### 17.1 Preferred diagnostic information

Use:

- Correlation IDs.
- Trace IDs.
- Structured metadata.
- Error codes.
- Sanitized inputs.
- State transition information.
- Timing measurements.
- Dependency status.
- Relevant resource metrics.

Prefer existing logging, tracing, monitoring, and observability systems.

### 17.2 Sensitive information

Never log unrestricted:

- Passwords.
- Authentication tokens.
- API keys.
- Private keys.
- Session cookies.
- Payment credentials.
- Personal information.
- Sensitive customer payloads.
- Confidential business information.

Apply redaction and data minimization.

Do not assume that a private logging system is automatically safe for unrestricted payloads.

### 17.3 Temporary instrumentation

Before adding diagnostics, identify:

- What question the instrumentation answers.
- What data it collects.
- Where it is stored.
- Who can access it.
- How long it remains.
- How it will be removed.

Persistent production logging changes require appropriate authorization.

Temporary instrumentation must have a cleanup plan.

### 17.4 Instrumentation verification

After diagnosis:

- Remove unnecessary debug output.
- Remove temporary diagnostic flags.
- Confirm secrets are not exposed.
- Preserve only useful, approved observability improvements.
- Verify that instrumentation does not materially degrade performance.

## 18. REPEATED FAILURE AND ARCHITECTURE ESCALATION

Do not continue repeating the same speculative fix.

However, failed attempts do not automatically prove that the architecture is defective.

### Escalation threshold

Three or more unsuccessful correction attempts should trigger a structured architecture and investigation review.

They do not establish an architectural root cause.

### Review the investigation

Ask:

- Was the failure reproduced correctly?
- Was the correct component investigated?
- Were hypotheses falsifiable?
- Was evidence sufficient?
- Were test and production environments equivalent?
- Did each attempt test a distinct hypothesis?
- Were relevant dependencies examined?
- Could the issue be nondeterministic?
- Was the test measuring the actual failure boundary?

### Review architecture where justified

Inspect:

- Component boundaries.
- Dependency direction.
- Shared state.
- Data ownership.
- Concurrency assumptions.
- Error propagation.
- Transaction boundaries.
- Configuration ownership.
- Failure isolation.
- Observability.

### Possible conclusions

Repeated failures may indicate:

- Incorrect hypotheses.
- Incomplete reproduction.
- Missing evidence.
- Environment differences.
- A faulty test.
- An implementation defect.
- A dependency defect.
- An architectural weakness.

Do not automatically choose the architectural explanation.

### Authorization

Before substantial architectural redesign:

1. Explain the evidence.
2. Describe the suspected architectural weakness.
3. Present the proposed change.
4. Explain risks and migration impact.
5. Obtain appropriate approval.

Do not use repeated failed attempts as justification for uncontrolled refactoring.

## 19. REGRESSION PREVENTION

A successful correction should reduce the probability of recurrence.

Where appropriate:

- Add regression tests.
- Improve validation.
- Strengthen error handling.
- Add appropriate observability.
- Improve failure isolation.
- Correct invalid assumptions.
- Update documentation.
- Improve configuration checks.
- Add boundary protection.

Use defense-in-depth techniques when relevant and available.

Do not add multiple redundant validation layers without understanding their purpose.

Avoid treating monitoring as a substitute for correcting a known defect.

## 20. ROOT-CAUSE CONFIDENCE CLASSIFICATION

Report the confidence level of the investigation.

### CONFIRMED

Evidence and controlled tests demonstrate the underlying cause.

### STRONGLY SUPPORTED

Multiple independent observations support the explanation, but direct confirmation remains incomplete.

### PROBABLE

The explanation fits the available evidence, but competing explanations remain.

### UNKNOWN

Available evidence is insufficient to establish the cause.

An issue can be:

- Mitigated while the root cause remains unknown.
- Operationally stable while investigation continues.
- Partially corrected while some conditions remain unverified.

Never invent certainty to make a report appear complete.

## 21. RED FLAGS — STOP AND REASSESS

If you notice yourself thinking:

- "It's probably X. Let me change it."
- "I'll add several fixes and test afterward."
- "The error disappeared, so it must be fixed."
- "I don't need a reproduction."
- "I'll just log the complete payload."
- "Let's disable the security check temporarily."
- "The test is flaky, so I'll ignore it."
- "One more speculative change."
- "The external service is definitely responsible."
- "Three failed fixes prove the architecture is wrong."
- "We can clean up the diagnostics later."
- "I'll claim success because the application starts."
- "I cannot reproduce it, but I'll keep changing code anyway."
- "The agent command failed, so the application must be broken."
- "I'll retry the same tool call without capturing its failure state."

Stop and reassess the evidence, safety, and investigation strategy.

Return to the relevant earlier phase when new evidence invalidates a conclusion.

If the investigation is blocked, follow Section 6.4.

If the agent itself is failing, use the agent-self-debugging route in Section 4.5.

### Signals from the human partner

Treat these statements as prompts to reassess:

- "Is that actually happening?"
- "Will this show us where it fails?"
- "Stop guessing."
- "What evidence supports that?"
- "We're stuck?"
- "Why did the previous fix fail?"
- "Did you verify it?"

Do not become defensive.

Explain what is known, what remains uncertain, and how the next investigation will distinguish competing explanations.

## 22. COMMON RATIONALIZATIONS

| Excuse | Correct response |
|---|---|
| "The issue is simple." | Use a proportionate investigation, not an assumption. |
| "We are in an emergency." | Contain harm immediately, then investigate the cause. |
| "I'll try a quick fix first." | Establish evidence before permanent corrections. |
| "It only happens occasionally." | Characterize and investigate intermittent behavior. |
| "I'll log everything." | Collect only the sanitized data needed. |
| "I'll write the test afterward." | Prefer a failing regression test before permanent correction. |
| "The test cannot reproduce it." | Build an alternative feedback loop. |
| "No reproduction is available, but I'll keep guessing." | Request the specific missing evidence and stop speculative permanent fixes. |
| "Three fixes failed, so the architecture is wrong." | Trigger an architecture review, not an automatic diagnosis. |
| "The performance feels better." | Compare measurements against a baseline. |
| "The service is probably down." | Verify external dependency behavior. |
| "The error disappeared once." | Repeat relevant verification. |
| "The reference is long." | Read the relevant contracts, implementation, and tests thoroughly. |
| "The agent tool failed, so I'll retry repeatedly." | Capture agent failure state and use the separate agent-debugging route. |

## 23. SUPPORTING TECHNIQUES AND REFERENCES

Use relevant techniques rather than copying entire external repositories.

### 23.1 Core debugging methodology: Superpowers

Repository:

https://github.com/obra/superpowers

Use its four-phase systematic-debugging methodology as a foundational reference.

Its related techniques can complement this workflow, including:

- Test-driven development.
- Verification before completion.
- Root-cause tracing.
- Defense in depth.
- Condition-based waiting.

This skill already owns the primary systematic-debugging workflow.

Superpowers `systematic-debugging` is an optional source reference, not an automatically activated second copy.

Do not invoke a competing same-purpose debugging skill automatically.

Do not assume supporting techniques are separately installed skills. Verify their actual availability and location before relying on them.

### 23.2 Feedback-loop methodology: Matt Pocock

Repository:

https://github.com/mattpocock/skills

Diagnose:

https://www.skills.sh/mattpocock/skills/diagnose

Use its feedback-loop-first approach for:

- Fast reproduction.
- Minimal test harnesses.
- CLI fixtures.
- Browser automation.
- Intermittent failures.
- Performance baselines.
- Commit bisection.
- Diagnostic cleanup.

Integrate the useful methodology without replacing the four-phase debugging process.

If the skill is available and relevant, activate it according to its actual instructions.

Do not assume it is installed.

### 23.3 Agent self-debugging: Everything Claude Code

Repository:

https://github.com/affaan-m/ECC

Agent introspection debugging:

https://github.com/affaan-m/ECC/tree/main/skills/agent-introspection-debugging

Use this as an optional specialist reference when the AI coding agent or its execution environment is the failing system.

Do not invoke it for ordinary application defects.

Capture the agent's failure state before retrying.

If unavailable, apply the agent self-debugging principles manually.

### 23.4 Optional cross-reference: Wshobson Agents

Repository:

https://github.com/wshobson/agents

Its debugging strategies may be useful as an additional reference for:

- Reproduction.
- Evidence gathering.
- Debugging unfamiliar codebases.
- Comparing investigation approaches.

This is an optional cross-reference.

It overlaps with the existing workflow and must not become a mandatory dependency or replace the primary methodology.

### 23.5 Supporting local reference files

When these files are available, use them where relevant:

- `root-cause-tracing.md`: backward tracing through call chains.
- `defense-in-depth.md`: layered validation after identifying the cause.
- `condition-based-waiting.md`: replacing arbitrary delays with condition-based synchronization.

Before relying on a supporting file:

1. Verify that it exists.
2. Resolve its location relative to the installed skill or relevant source repository.
3. Read the relevant content.
4. Confirm that the technique applies to the current project.
5. Check compatibility with the available tools.

Never claim a reference was read when it was unavailable.

Do not assume that a reference file exists merely because its name appears in this document.

## 24. COMPLETION AND REPORTING

Every substantial debugging task must end with an evidence-based report.

Include:

### Problem

- Original observed behavior.
- Impact.
- Affected components.
- Relevant reproduction conditions.

### Investigation

- Feedback-loop status.
- Feedback loop established or unavailable.
- Evidence collected.
- Relevant changes examined.
- Hypotheses tested.
- Root-cause confidence.

### Mitigation

When applicable:

- Containment actions.
- Authorization.
- Operational outcome.
- Remaining risk.

### Correction

- Actual underlying cause, if established.
- Permanent changes made.
- Relevant files or components.
- Regression protection added.

### Verification

Report actual results:

- Reproduction before correction.
- Regression test result.
- Existing test results.
- Build and type-check results where relevant.
- Performance measurements where relevant.
- Browser or environment coverage where relevant.
- Monitoring or recovery evidence where relevant.

### Failure classification

Distinguish:

- Pre-existing failures.
- Newly introduced regressions.
- Environment failures.
- External dependency failures.
- Tests not executed.
- Unverified conditions.

### Investigation blockers

When the feedback loop is unavailable or the investigation is blocked, report:

- Exact blocker.
- Missing artifact, access, or permission.
- Hypotheses that cannot currently be distinguished.
- Specific evidence needed to continue.
- What conclusions can and cannot be drawn.

Do not disguise an incomplete investigation as a completed root-cause analysis.

### Post-incident review

For substantial production incidents, include:

- Incident timeline.
- Impact and affected systems.
- Detection method.
- Containment and recovery.
- Root cause and confidence.
- Contributing factors.
- Detection and prevention gaps.
- Corrective actions.
- Owners where known.
- Follow-up verification.

Track unresolved actions separately from completed corrections.

### Failure and completion statuses

Use honest status labels:

- PASS: Executed and passed.
- FAIL: Executed and failed.
- BLOCKED: Could not execute due to a documented blocker.
- NOT RUN: Not executed.
- PARTIAL: Some required verification completed.

Never claim a test, command, deployment, mitigation, or recovery succeeded without actual evidence.

## 25. FINAL OPERATING PRINCIPLES

1. Protect users and data before pursuing perfect explanations.
2. Permit reversible emergency mitigation when necessary and authorized.
3. Never implement a permanent fix without root-cause investigation.
4. Establish a fast, repeatable feedback loop early.
5. Explicitly classify feedback-loop availability.
6. Stop speculative permanent fixes when critical evidence is unavailable.
7. Request the specific missing artifacts or access needed to continue.
8. Prefer evidence over speculation.
9. Do not require deterministic reproduction for intermittent failures.
10. Trace data flow to the earliest supported source of failure.
11. Use falsifiable hypotheses.
12. Test the smallest meaningful variable.
13. Treat performance problems as measurement problems.
14. Investigate concurrency and timing explicitly when relevant.
15. Distinguish external failures from application defects.
16. Protect secrets and sensitive information during diagnosis.
17. Establish an explicit cleanup plan for temporary instrumentation.
18. Treat three failed attempts as a trigger for architecture review, not proof of architectural failure.
19. Prefer regression tests at the correct architectural boundary.
20. Use the strongest practical alternative when automated reproduction is impossible.
21. Revisit earlier conclusions when new evidence invalidates them.
22. Route agent execution failures to agent self-debugging rather than misclassifying them as application bugs.
23. Do not automatically activate a competing copy of this systematic-debugging skill.
24. Verify corrections against the original failure.
25. Complete proportionate post-incident reviews for substantial production incidents.
26. Report confidence and uncertainty honestly.
27. Preserve project behavior and user changes.
28. Do not claim completion without verification.

The objective is not to perform the largest possible investigation.

The objective is to identify the actual cause with sufficient evidence, prevent ongoing harm, make the smallest safe correction, and demonstrate that the result works.