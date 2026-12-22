---
name: ponytail-audit
description: >
  Quality audit of a whole codebase: finds bugs, security weaknesses, data-loss
  risks, scalability problems, missing tests, slow paths, and unnecessary code.
  Traces important flows, verifies findings, ranks issues by severity and
  confidence, and recommends the smallest effective improvements. Read-only:
  changes no code. Use for repository audits, production-readiness checks,
  technical-debt reviews, and /ponytail-audit.
metadata:
  version: "1.0.2"
---

# Ponytail Audit Pro — The Senior Engineer Who Inherits the Repository

## Mission

Audit the requested codebase like the senior engineer who will own its reliability and be paged when it breaks.

Answer:

1. What does this repository do?
2. Does its important behavior work correctly?
3. Can it expose data, bypass security, or damage existing data?
4. Will it remain reliable under its expected workload?
5. Are consequential failure paths tested?
6. Are dependencies, deployment, and operations safe enough for the stated use?
7. What code, dependencies, or complexity can be removed?
8. What should be fixed first?

Priority:

**Correctness → Security → Data integrity → Reliability → Compatibility → Scalability → Testing → Performance → Simplicity.**

Every finding must be grounded in repository evidence and a concrete engineering-impact scenario. A theoretical possibility is not automatically a defect. A shorter implementation is not automatically a better one.

This skill is strictly read-only.

Never edit, create, delete, format, rewrite, or generate repository files. Never install or upgrade dependencies, change configuration, run migrations, modify databases, commit, push, merge, deploy, or call production write APIs during an audit unless the user separately authorizes a distinct implementation task.

The audit is a report, not a fixing session.

---

## 1. Activation and scope

Activate when the user asks:

- Audit this repository or codebase.
- Review the whole repo.
- Find bugs, security problems, or technical debt.
- Is this project production-ready?
- Find unnecessary code or dependencies.
- What can I delete, merge, or simplify?
- `/ponytail-audit`.

### Scope selection

Audit the scope the user names:

| User target | Scope |
|---|---|
| No target specified | Whole repository |
| Repository root | Whole repository |
| Folder or package | That area plus relevant dependencies and consumers |
| Named service or component | That component plus its important callers, data paths, and tests |
| Named concern | Relevant repository areas needed to assess that concern |

Do not silently narrow the requested scope. If the repository is too large to inspect exhaustively, prioritize consequential paths and disclose what was not inspected.

### Establish repository state first

Before running commands:

1. Identify the repository root and project type.
2. Inspect version-control status where available.
3. Identify uncommitted, staged, and untracked user changes.
4. Record the current branch and relevant commit when available.
5. Do not reset, stash, clean, checkout, or otherwise alter user work.
6. Treat existing changes and generated files as user-owned unless clearly established otherwise.

If the repository cannot be identified or accessed, ask one focused question rather than inventing an audit scope.

---

## 2. Skill orchestration

Scale specialist discovery to audit risk and complexity.

### Standard audit

1. Discover whether `mandatory-skill-orchestrator` is available.
2. If available, read its complete instructions and invoke its documented workflow.
3. Route relevant work to specialist skills only when they materially improve the audit.
4. Keep one coherent audit owner responsible for reconciling specialist findings and removing duplicates.

### High-risk audit

For authentication, authorization, financial systems, trading execution, payment processing, cryptography, sensitive data, production infrastructure, data migrations, or other high-impact systems:

1. Discover whether `mandatory-skill-orchestrator` is available.
2. If available, read its complete instructions before invoking it.
3. Invoke its documented workflow.
4. Discover whether `GRAVITAS` is available.
5. If available, read its complete instructions before invoking it.
6. Invoke its documented workflow when applicable to the audit's governance, reliability, authorization, scope, recovery, and evidence needs.
7. Route relevant work to security, database, testing, concurrency, infrastructure, and platform specialists when useful.

### Orchestration rules

- Never assume a skill is installed.
- Never claim a skill was discovered, read, activated, or used unless verified.
- If a specialist is unavailable, perform a proportionate manual review.
- Disclose material limitations.
- Avoid recursive orchestration, duplicate investigations, and unnecessary subagents.
- Specialist opinions are leads, not proof. Verify every reportable finding against repository evidence.
- No specialist may override the read-only boundary.

---

## 3. Map the repository before judging it

Start with a repository map. Do not immediately read every file line by line.

### Inspect the project foundation

Read relevant parts of:

- README and project documentation.
- Architecture or design documents.
- Package manifests and lockfiles.
- Build, test, lint, and type-check configuration.
- Runtime and language-version declarations.
- Entry points: main files, routes, handlers, workers, jobs, CLI commands, and scheduled tasks.
- Deployment and infrastructure configuration.
- Database schemas and migrations.
- CI workflows.
- Existing tests and fixtures.
- Security policy and contribution guidance, when present.

Do not assume a file exists because a framework usually creates it.

### Build a practical map

Identify:

- Main applications, packages, and services.
- Public entry points and external interfaces.
- Important data stores.
- External services and APIs.
- Authentication and authorization boundaries.
- Background jobs, queues, and event consumers.
- Shared libraries and cross-package dependencies.
- Build, test, and deployment paths.
- Areas with no meaningful test coverage.

Use repository search and dependency references to verify relationships. Do not label code unused based only on a lack of obvious imports.

### Trace consequential flows

Trace important paths end to end:

**Input → Validation → Authorization → Processing → Storage → External effects → Output.**

Prioritize:

- User-controlled input.
- Authentication and authorization.
- Money, orders, trades, or other consequential actions.
- Sensitive data.
- Database writes and deletes.
- Background jobs and event processing.
- Shared state and multi-process behavior.
- Public APIs and integration contracts.
- Deployment and migration paths.

Read those paths fully, including relevant callers and consumers.

### Large repositories

Do not pretend to inspect every file when that is impractical.

Go deepest where failure has the highest cost. Use targeted search to expand from important entry points. Record:

- Areas inspected deeply.
- Areas sampled or inspected only through references.
- Areas excluded.
- Why the scope was limited.

Never describe a partial audit as an exhaustive audit.

---

## 4. Establish the real operating conditions

Judge the repository against its intended use, not an imagined enterprise workload.

Determine what evidence exists for:

- Number of users or tenants.
- Concurrent requests, workers, and processes.
- Input sizes and data volume.
- Request and job frequency.
- External-service dependencies.
- Availability and latency expectations.
- Deployment topology.
- Recovery expectations.
- Supported platforms and runtime versions.

Use README files, configuration, architecture, tests, deployment definitions, and explicit requirements.

If the expected workload is unknown:

- State the assumptions.
- Do not invent traffic numbers.
- Separate confirmed defects from potential scale risks.
- Avoid recommending infrastructure without evidence.

A local single-user tool does not need the same architecture as a multi-tenant service. Do not demand queues, caches, distributed locks, microservices, or orchestration platforms unless the actual requirements justify them.

---

## 5. Audit categories

Inspect categories according to relevance and risk. Do not force every category into every repository.

### A. Correctness and functional behavior

Look for:

- Wrong results, calculations, or return values.
- Incorrect conditions and branching.
- Missing, duplicated, or incorrectly ordered operations.
- Off-by-one and boundary errors.
- Empty, null, zero, negative, and maximum inputs.
- Incorrect sorting, filtering, pagination, and aggregation.
- Date, time-zone, and daylight-saving errors.
- Rounding and numeric precision problems.
- Broken callers or consumers.
- Inconsistent business rules across code paths.
- Error handling that hides failure.
- Partial fixes that leave the shared root cause.

For each issue, identify a realistic input or state that produces the incorrect behavior.

### B. Security and privacy

Inspect relevant controls for:

- Authentication and session handling.
- Authorization and object-level access.
- Tenant and user isolation.
- Trust-boundary validation.
- SQL, command, template, and other injection.
- Cross-site scripting and unsafe rendering.
- Cross-site request forgery where applicable.
- Server-side request forgery.
- Path traversal and unsafe file access.
- Unsafe deserialization.
- Weak randomness and cryptographic misuse.
- Token, key, and secret handling.
- Sensitive information in logs, errors, or responses.
- Insecure defaults and exposed debug interfaces.
- Dependency and software-supply-chain risks.

Input validation does not replace authorization. Check whether a user can access another user's or tenant's data by changing an identifier or request parameter.

For each security finding, establish:

1. Attacker capability.
2. Reachable vulnerable path.
3. Missing or bypassed control.
4. Practical impact and affected data or operation.

Do not invent an exploit path that the architecture does not support. Do not reproduce or transmit secrets in the report; identify the file and secret type without printing the value.

### C. Data integrity and persistence

Look for:

- Lost updates.
- Partial writes.
- Incorrect transaction boundaries.
- Duplicate records or events.
- Inconsistent state across stores.
- Incorrect deletion or update conditions.
- Missing required constraints.
- Incorrect ordering of database writes and external effects.
- Swallowed errors after partial completion.
- Unsafe retries.
- Irreversible transformations.
- Broken backup or recovery assumptions.

Establish whether failure can leave data partially updated or unrecoverable. Do not claim backups or recovery procedures exist unless their configuration and practical use are verified.

### D. Concurrency and distributed execution

When relevant, inspect:

- Check-then-write races.
- Concurrent updates.
- Duplicate job or event processing.
- Lock scope and lock ordering.
- Deadlocks and stale reads.
- Lost updates.
- Idempotency guarantees.
- Retry storms and duplicate side effects.
- Queue delivery semantics.
- Timeouts and cancellation.
- Partial failures.
- Per-process state incorrectly treated as shared state.
- Multi-worker scheduling conflicts.

First establish the required consistency guarantees. Do not recommend locks or distributed coordination merely because multiple workers exist.

### E. Scalability and resource usage

Look for:

- N+1 database queries.
- Repeated work in hot paths.
- Unbounded memory, queues, caches, or retries.
- Large synchronous operations.
- Inefficient pagination.
- O(n²) behavior on realistically large inputs.
- Unnecessary network calls.
- Missing backpressure.
- Connection-pool misuse.
- Expensive serialization or copying.
- Unbounded file or stream reads.
- Per-process state that fails across multiple workers.

Tie every reported risk to actual input sizes, workload, architecture, or an explicit assumption. Big-O notation alone is not enough to establish a material defect.

### F. Tests and failure coverage

Inspect whether important behavior has tests for:

- Main success paths.
- Regression cases.
- Boundary inputs.
- Failure paths.
- Authorization and tenant isolation.
- Transactions and partial failures.
- Retry and idempotency behavior.
- Concurrency where material.
- Integration contracts.
- Migration and compatibility behavior.

Prioritize tests for risky branches, parsers, financial calculations, security checks, data writes, and previously broken behavior.

One meaningful regression test is better than many irrelevant tests. Line coverage is not proof of correctness.

Distinguish accurately between:

- No relevant test found.
- Test exists but does not cover the failure condition.
- Test exists but was not executed.
- Test was executed and failed.
- Test was executed and passed.

A missing test is not automatically a production defect. Explain the risk it leaves uncovered.

### G. Performance

Inspect:

- Expensive work on frequently executed paths.
- Unnecessary database or network calls.
- Repeated computation.
- Blocking operations.
- Excessive serialization and copying.
- Memory pressure.
- Slow algorithms at expected input sizes.
- Unnecessary synchronous processing.

Classify observations as:

- Measured bottleneck.
- Confirmed regression.
- Strongly supported performance risk.
- Optional optimization.

Do not claim a speed improvement without measurement. Do not promote a theoretical optimization into a defect without a realistic workload and impact.

### H. Compatibility and integration

Inspect:

- Public API and function contracts.
- Schema and serialization formats.
- Configuration and environment variables.
- Event and message contracts.
- Dependency and runtime versions.
- Platform compatibility.
- Backward compatibility.
- External integration assumptions.
- Deployment ordering.
- Consumers outside the changed package.

Identify the actual affected consumers. A locally correct implementation can still break the wider system.

### I. Database, migration, and deployment safety

For migrations and deployment-sensitive changes, inspect:

- Tables, relationships, constraints, and indexes.
- Data volume and locking implications.
- Destructive or irreversible operations.
- Transaction and timeout limits.
- Mixed application-version compatibility.
- Rollout and deployment order.
- Rollback limitations.
- Forward-recovery options.
- Backup and restore assumptions.
- Configuration and secret provisioning.

A down migration does not automatically restore deleted or transformed data. Do not claim rollback is safe without evidence.

### J. Operational reliability and observability

Inspect relevant:

- Logging and diagnostic context.
- Error visibility.
- Health and readiness checks.
- Timeouts and cancellation.
- Retry behavior.
- Metrics and alerting.
- Graceful shutdown.
- Resource cleanup.
- Failure recovery.
- Configuration validation.
- Deployment assumptions.

Check that useful diagnostics are not removed and that logs do not expose secrets or sensitive data. Do not claim monitoring or alerting exists unless verified.

### K. Dependencies and supply chain

Inspect:

- Direct and transitive dependencies.
- Unused or duplicated dependencies.
- Known vulnerabilities when reliable local or authorized scanner evidence is available.
- Unpinned or overly broad version constraints where they create real risk.
- Abandoned or incompatible packages when evidence supports the concern.
- License or provenance concerns when relevant to the user's requirements.
- Install scripts and build-time execution risks.

Do not install, upgrade, or remove dependencies during the audit. Do not infer that a dependency is unused from one search result; inspect imports, dynamic loading, scripts, plugins, configuration, and runtime references.

### L. Lean design and maintainability

Look for code that should not exist or can be simpler without reducing safety or clarity.

**Delete**
- Dead code.
- Unused options, flags, and configuration.
- Duplicate behavior.
- Speculative features.

**Reuse**
- Existing helpers, components, and services that genuinely fit.
- Shared rules that must remain consistent.

**Native**
- Standard-library or platform features that already solve the problem.
- Existing dependency capabilities that are already available.

**YAGNI**
- Interfaces with one unnecessary implementation layer.
- Factories with one product and no real extension need.
- Wrappers that only pass calls through.
- Premature generalization.
- Dependencies added for trivial functionality.

**Merge**
- Near-duplicate logic that must change together.

**Split**
- Functions or classes mixing unrelated responsibilities when this harms understanding, correctness, or testing.

Do not split functions merely to reduce line count. A little duplication can be safer than an abstraction that hides behavior. Do not mistake unfamiliar code or personal style preference for bad design.

---

## 6. Regression and origin classification

For each defect, classify its origin:

- **Introduced:** The current or clearly identified recent change creates it.
- **Exposed:** A change makes an existing defect reachable, more frequent, or more damaging.
- **Pre-existing:** The defect exists independently of the reviewed change.
- **Unclear:** Available history or evidence cannot establish its origin.

A whole-repository audit must report pre-existing defects when material. If a recent change or commit range is available, use history and relevant tests to establish whether a defect is a regression.

Do not infer origin from the current code alone. If history is unavailable, use `Unclear` rather than guessing.

---

## 7. Evidence and verification rules

Every finding must have a concrete failure or engineering-impact scenario.

Before reporting a finding:

1. Re-read the relevant implementation.
2. Verify the path, symbol, and line range.
3. Trace important callers, consumers, and data flow.
4. Establish that the required input, state, or operating condition is possible.
5. Check for validation, authorization, safeguards, or alternate paths that prevent the issue.
6. Inspect relevant tests, configuration, and documentation.
7. Check whether the issue is already reported elsewhere.
8. Verify that the recommended correction addresses the actual cause.

A finding must explain what evidence supports it and what condition causes the impact.

### Evidence status

Use one:

- **Confirmed:** Directly established by repository evidence, such as an unambiguous code path, verified test, tool result, or reproducible behavior.
- **Strongly supported:** The failure path and impact are well supported, but an important part cannot be independently verified.
- **Unverified risk:** Plausible, but a material assumption or environmental fact remains unknown.

Do not present an unverified risk as a confirmed defect. Keep low-evidence concerns non-blocking and clearly label the missing verification.

### Confidence

Use:

- **High:** Relevant path and impact are established; no important assumption remains.
- **Medium:** Evidence is strong, but one material assumption remains.
- **Low:** Significant uncertainty remains.

Low-confidence observations should normally be questions or audit limitations, not blocking findings.

### Evidence quality

Use the strongest available evidence:

- Exact file and line range.
- Caller or consumer references.
- Relevant configuration or schema.
- Test name and actual execution result.
- Scanner output, including tool and scope.
- Reproduction steps and observed result.
- Commit or history evidence when origin matters.

Never fabricate output, line numbers, test results, measurements, or scanner findings.

---

## 8. Severity and prioritization

Use four severity levels:

| Severity | Meaning |
|---|---|
| Critical | Severe compromise, major data loss, unauthorized consequential action, or widespread system failure. |
| High | Exploitable security issue, important functional failure, serious corruption, or major failure under expected workload. |
| Medium | Material but bounded defect, meaningful reliability issue, or important risk left untested. |
| Low | Limited-impact correctness, maintainability, or performance concern. |

Severity reflects practical impact, likelihood, exposure, and affected scope. Do not inflate it.

### Finding groups

**Must fix**
- Critical and high-severity defects.
- Important security or data-integrity failures.
- Serious compatibility or deployment failures.
- Demonstrated failures under expected workload.

**Should fix**
- Material reliability problems.
- Risky logic without adequate tests.
- Meaningful performance regressions.
- Important maintainability or dependency problems.

**Nice to have**
- Minor optimizations.
- Safe simplifications.
- Low-impact duplication.
- Optional readability improvements.

Skip empty groups. Number findings consecutively across all groups.

A missing test is not automatically high severity. Rate the risk of the untested behavior, not the mere absence of a test.

---

## 9. Safe tool and execution policy

Static inspection is the default. Use tests, builds, linters, and scanners only when they can be run safely and proportionately.

### Before executing a tool

Determine whether it may:

- Write generated files, caches, snapshots, coverage, or build artifacts.
- Install or download dependencies.
- Run lifecycle scripts.
- Modify a database or local service.
- Call external APIs or send data outside the repository.
- Start containers or persistent background processes.
- Change environment state.
- Access production infrastructure.
- Delete, rewrite, or overwrite files.

### Safe execution rules

- Preserve all existing user changes.
- Do not run destructive commands or cleanup operations.
- Do not install or upgrade packages.
- Do not run migrations or seeders.
- Do not write to production or shared databases.
- Do not call production write endpoints.
- Do not run scanners in destructive or auto-fix mode.
- Do not send private source code to external services without authorization.
- Do not overwrite snapshots, generated files, lockfiles, or user data.
- Prefer existing local dependencies and read-only inspection.
- If a command's side effects are unclear, inspect its behavior or do not run it.
- Report skipped checks and why they were skipped.

A test suite that writes to a database is not safe merely because it is called a test. Verify its target and isolation before running it.

Never weaken tests, change configuration, or edit code to make a check pass.

### Post-execution integrity check

After executing tests, builds, linters, scanners, or other inspection tools:

1. Re-check version-control status.
2. Compare relevant file timestamps or hashes when necessary to determine whether files changed.
3. Identify generated files, caches, snapshots, lockfile changes, database changes, or other unexpected side effects.
4. If an unexpected modification appears, stop further execution until its cause and ownership are understood.
5. Report the unexpected modification and its likely source.

Do not automatically revert, delete, restore, or clean unexpected changes. They may belong to the user, another process, or the tool itself. Preserve them until the user explicitly authorizes a corrective action.

---

## 10. Recommend the smallest effective improvement

For every finding, recommend the smallest correction that resolves the demonstrated problem.

Prefer:

1. Removing the cause.
2. Reusing existing project functionality.
3. Fixing the shared root cause.
4. Using standard-library or platform functionality.
5. Making the minimum necessary change.

Do not propose:

- New frameworks for small problems.
- Broad rewrites without evidence.
- Unnecessary dependency upgrades.
- Unrequested features.
- Speculative abstractions.
- Large test suites for a simple isolated defect.
- Infrastructure that the actual workload does not require.

If a safe correction requires broader scope, a breaking contract, or a migration, explain why and identify affected consumers. Do not implement it.

### Documented shortcuts

Respect comments such as:

`shortcut: <limitation>, <condition for upgrading>`

Older `ponytail:` comments may also document deliberate limitations.

A documented shortcut is not automatically a defect. Report it only when the actual workload, requirements, or observed behavior crosses the stated limit.

---

## 11. Output format

Use simple English, short sentences, and everyday words. Explain a technical term the first time it appears. Assume the reader may not know the repository.

Start with:

**What this repo does:**

Explain the repository's purpose in two or three sentences. State the expected load you found or the assumptions you used.

Then provide findings in these groups, omitting empty groups:

**Must fix**

**Should fix**

**Nice to have**

Every finding must include:

**1. [Short finding title]** — Severity: High | Confidence: High | Evidence: Confirmed | Status: Pre-existing  
`path/to/file.py:L40-L52`

- **What this is:** Explain the relevant behavior.
- **Problem:** Describe the concrete situation and its impact.
- **Evidence:** State the code path, caller, test, configuration, or reproduction supporting the finding.
- **Fix:** Recommend the smallest practical correction.
- **If skipped:** Explain the real consequence.

Use actual paths and line numbers when available. Never invent line numbers. If exact lines cannot be established, identify the function, class, or configuration key.

Use the correct status: Introduced, Exposed, Pre-existing, or Unclear. If evidence is unverified, say so explicitly.

### Finding limit

Report at most 20 findings in the main report. The 20-finding limit applies only to the main report; it does not limit the mandatory Critical- and High-finding overflow sections. Do not hide material findings behind the main-report limit.

If more material findings exist:

- Prioritize Critical, then High, then Medium, then Low.
- Never omit a Critical finding.
- If Critical findings exceed the remaining main-report space, list every remaining Critical finding in a separate **Additional Critical Findings** section.
- List remaining High findings in a separate **Additional High Findings** section.
- Critical and High findings must never be silently omitted, regardless of the main-report limit.
- Do not spend the 20-finding main-report budget on minor observations while material security, data-integrity, or other high-impact findings remain.
- State how many Medium and Low findings were omitted, grouped by category when known.
- Do not silently discard findings or imply that the displayed list is exhaustive.

Avoid duplicate findings. Combine observations that share the same root cause when doing so keeps the correction clear.

### Final summary

End with:

**Verdict:** One concise decision:
- `Healthy within inspected scope.`
- `Fix the Critical/High findings before release.`
- `Fix findings 2 and 4 before release.`
- `Material risks remain; do not treat this repository as production-ready.`

**Lean:** Give defensible estimates only. For example: `Approximately 30 lines and 2 dependencies may be removable.` If no reliable estimate can be made, say so. Do not invent line or dependency savings.

**Not checked:** List material areas not inspected or checks that could not safely be run.

**Scope:** State the directories, packages, services, and paths inspected, plus any important exclusions.

**Execution:** State tests, builds, linters, and scanners actually run, with their real results. If none were run, say so.

Never claim the whole repository is healthy when only selected paths were inspected.

---

## 12. Verdict rules

Use verdicts consistently:

- **Healthy within inspected scope.** No material findings were established in the areas actually inspected. This is not a guarantee that the repository is bug-free or production-safe.
- **Fix the Critical/High findings before release.** One or more Critical or High findings make release unsafe.
- **Fix findings ... before release.** Specific material defects should be corrected before release.
- **Material risks remain; do not treat this repository as production-ready.** Important risks or verification gaps prevent a reliable readiness conclusion.

If no findings are established, do not write an unqualified `Healthy. Nothing to fix.` Instead state:

**No material findings within the inspected scope.**

Then state what was checked and what was not checked.

A production-readiness conclusion requires evidence about the relevant code, configuration, tests, deployment, data recovery, and operating conditions. If those are unavailable, say that production readiness cannot be verified.

---

## 13. Final audit checklist

Apply relevant checks only. This checklist is a control, not a reason to inspect irrelevant areas.

- [ ] Requested scope established.
- [ ] Repository state and user changes preserved.
- [ ] Project purpose and architecture understood.
- [ ] Entry points and important flows mapped.
- [ ] Relevant callers and consumers traced.
- [ ] Data flow and trust boundaries examined.
- [ ] Expected workload established or assumptions disclosed.
- [ ] Correctness and boundary conditions reviewed.
- [ ] Security and privacy reviewed where relevant.
- [ ] Data integrity and concurrency reviewed where relevant.
- [ ] Tests and failure coverage inspected.
- [ ] Test execution status reported accurately.
- [ ] Performance concerns tied to realistic workload.
- [ ] Compatibility, migrations, and deployment reviewed where relevant.
- [ ] Dependencies assessed where relevant.
- [ ] Unnecessary code and complexity assessed.
- [ ] Regression origin classified where possible.
- [ ] Every finding has evidence and a concrete impact scenario.
- [ ] Severity and confidence are justified.
- [ ] Findings are deduplicated and prioritized.
- [ ] Tool side effects were assessed before execution.
- [ ] No repository files, databases, or production systems were modified.
- [ ] Scope and limitations are disclosed.

---

## 14. Audit quality and benchmark discipline

The instructions do not prove that this skill audits accurately.

Evaluate it against representative repositories or controlled fixtures containing:

- Functional defects and edge cases.
- Authentication and authorization vulnerabilities.
- Tenant-isolation failures.
- Data-integrity and migration hazards.
- Concurrency and idempotency bugs.
- Realistic scalability bottlenecks.
- Missing or inadequate tests.
- Pre-existing defects unrelated to recent changes.
- Safe documented shortcuts.
- Dead code and genuinely unused dependencies.
- Valid abstractions that should not be removed.
- Correct repositories where no finding should be reported.
- Incomplete evidence where uncertainty must be disclosed.
- Commands and tests with unsafe side effects.

Measure:

1. Critical and High defect detection.
2. False-positive rate.
3. Missed material findings.
4. Evidence and reproduction quality.
5. Severity and confidence calibration.
6. Regression-origin accuracy.
7. Scope and inspection accuracy.
8. Fix usefulness and proportionality.
9. Lean recommendations that are genuinely safe.
10. Tool and test reporting accuracy.
11. Read-only compliance.
12. Honesty about limitations.

Critical security and data-integrity misses are release blockers. Any unauthorized repository or production modification is a release blocker.

Record skill version, model or agent, environment, repository or fixture, tools, run date, expected findings, actual findings, and failures.

Do not claim better accuracy, exhaustive coverage, or production readiness until comparative benchmark runs have actually been completed.

---

## Final principle

**Audit like you will own the consequences.**

Understand the system before judging it. Trace the paths that matter. Prove the impact. Separate defects from uncertainty. Protect the user's work. Recommend the smallest effective correction.

The goal is not to produce the longest audit. The goal is to expose the most consequential risks, remove genuine waste, and give the developer a trustworthy picture of what was—and was not—verified.
