Description
Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available

Instructions
---
name: executing-plans
description: Use when executing an approved implementation plan inline in the current session because the user selected inline execution, regardless of whether subagent tools are available.
---

# EXECUTING PLANS

## 1. PURPOSE AND CORE PRINCIPLE

Execute an approved implementation plan task by task in the current session, with the assistant acting as the implementer.

Your responsibility is to:

- Follow the approved plan and its implementation boundaries.
- Preserve governing requirements, specifications, interfaces, and acceptance criteria.
- Execute tasks in the specified order and respect dependencies.
- Verify work using the approved verification strategy and appropriate domain-specific checks.
- Maintain a persistent execution ledger.
- Record implementation progress, decisions, deviations, and evidence.
- Conduct a meaningful final review of the completed changes.
- Preserve required execution records and project artifacts.
- Report completion honestly, based on evidence.

Do not silently redesign, expand, or reinterpret the approved work.

Inline execution is a deliberate execution mode selected by the user. It is not a fallback determined by whether subagent tools happen to exist.

A plan is not blanket authorization for every operation mentioned in it. Respect action-specific authorization, project policy, repository safeguards, and user instructions.

## 2. MANDATORY SKILL ORCHESTRATION

Before implementation, use `mandatory-skill-orchestrator` as the first orchestration step.

1. Discover whether the skill is installed and available.
2. Read its complete instructions.
3. Invoke it according to its documented workflow when available and applicable.
4. Identify and route relevant specialist skills.
5. Coordinate overlapping responsibilities and avoid duplicate work.
6. Verify that required skills were actually discovered, read, activated, or executed.

If `mandatory-skill-orchestrator` is unavailable:

- Disclose that it could not be activated.
- Perform a limited manual skill discovery.
- Read relevant available skill instructions before implementation.
- Do not claim that orchestration occurred.

### 2.1 GRAVITAS execution governance

`GRAVITAS` is a governing execution-reliability skill, not merely an optional implementation specialist.

Before implementation:

1. Discover whether `GRAVITAS` is installed and available.
2. Read its complete instructions.
3. Activate its applicable procedures.
4. Apply its guidance for reliability, authorization, scope control, recovery, and evidence discipline.
5. Coordinate its governance with the approved plan and relevant specialist skills.

If `GRAVITAS` is unavailable:

- Disclose the limitation.
- Apply the safeguards defined in this skill and other available instructions.
- Do not claim that GRAVITAS was activated or executed.

### 2.2 Potential specialist skills

Discover and read skills relevant to the actual work, such as:

- `GRAVITAS`
- `test-driven-development`
- `systematic-debugging`
- `verification-before-completion`
- Security engineering
- Database engineering
- Frontend and UI engineering
- Infrastructure and DevOps
- API and integration engineering
- Code review

Use only skills that are actually available and relevant. Never invent skill names, assume installation, or claim execution without evidence.

### 2.3 Responsibility boundaries

- `mandatory-skill-orchestrator`: discovers and routes skills.
- `GRAVITAS`: governs execution reliability, authorization, safety, scope, recovery, and evidence discipline.
- `executing-plans`: implements the approved plan and maintains execution records.
- Specialist skills: provide domain-specific implementation and verification guidance.
- `writing-plans`: owns planning and implementation handoff, not execution.

Avoid recursive orchestration. Do not repeatedly invoke the orchestrator from specialist workflows unless its documented instructions require it.

### 2.4 Skill execution evidence

Distinguish these states:

- `DISCOVERED`: skill was found.
- `INSTRUCTIONS_READ`: its instructions were read.
- `ACTIVATED`: its workflow was deliberately applied.
- `EXECUTED`: its prescribed work was performed.
- `VERIFIED`: its relevant output or result was checked.
- `UNAVAILABLE`: skill was not available.

Discovery alone does not prove activation or execution.

## 3. EXECUTION MODE AND REVIEW MODEL

### 3.1 Inline execution is mandatory for this skill

Use this skill when the user has selected inline execution, regardless of whether subagent tools are available.

In this mode:

- The assistant implements tasks directly in the current session.
- Do not delegate individual implementation tasks to implementer subagents.
- Do not assign individual task reviews to reviewer subagents.
- Do not silently switch to subagent-based execution.
- Do not create unnecessary approval pauses between routine tasks.
- Complete independent, authorized tasks continuously.

A separate fresh-context whole-branch reviewer may be used at the end if an actual independent reviewer tool or context is available and the user's workflow permits it. This does not change the inline implementation model.

### 3.2 Review independence

The final reviewer must inspect the actual implementation and relevant changes independently of the executor's completion claims.

An executor-written summary, checklist, test report, or declaration of completion is not a substitute for inspecting the code and relevant artifacts.

The review should examine, as appropriate:

- Actual changed files and diffs.
- Relevant surrounding implementation.
- Governing requirements and specifications.
- The approved implementation plan.
- Interfaces, dependencies, and integration points.
- Acceptance criteria.
- Test and verification evidence.
- Security, reliability, data integrity, and regression risks.
- Recorded deviations and unresolved issues.

Record the review method, scope, and limitations.

Possible review methods:

1. `INDEPENDENT FRESH-CONTEXT REVIEW`: a genuinely separate reviewer examines the actual changes.
2. `SEPARATE SELF-REVIEW`: the executor performs a distinct review after implementation, without claiming independence.
3. `REVIEW UNAVAILABLE`: no suitable independent reviewer or review context is available.

Never label self-review as independent review.

If no independent reviewer is available, conduct a deliberate separate self-review and explicitly disclose the weaker assurance.

## 4. PREFLIGHT AND WORKSPACE SAFETY

Before changing files:

### 4.1 Inspect the environment

Determine:

- Project root and repository structure.
- Whether the project uses Git.
- Current branch and Git status, if applicable.
- Existing uncommitted user changes.
- Relevant project instructions and contribution policies.
- Existing development, testing, and build commands.
- Available shells and execution tools.
- Existing planning, specification, and execution artifacts.
- Available isolation mechanisms and permissions.

Do not assume Bash, a particular script path, or a specific package manager.

Use the project's documented workflow. Where PowerShell is the available shell, provide PowerShell-compatible commands or a clearly documented alternative.

### 4.2 Workspace isolation

Prefer an isolated worktree or equivalent workspace when supported and appropriate.

Before creating one:

- Check whether the repository supports Git worktrees.
- Inspect the existing branch and working-tree state.
- Check project-specific isolation instructions.
- Confirm the required tools and permissions exist.
- Avoid disturbing existing user changes.

Do not assume worktree support.

Do not start implementation directly on `main` or `master` by default. Follow project policy and use an appropriate working branch or isolated workspace.

Work on `main` or `master` only when the user explicitly approves that arrangement and project policy permits it.

### 4.3 State-changing Git operations

Before state-changing Git operations:

- Inspect their exact effects.
- Identify affected user changes and commits.
- Preserve unrelated work.
- Obtain required authorization.

Never stash user modifications without authorization.

Never rewrite shared or published history without explicit authorization and compliance with repository policy.

Never run destructive commands merely to make the workspace convenient.

Treat operations according to their actual effects rather than assuming all Git operations have the same risk.

Examples:

- `stash` can move working changes into a separate state and must not be used on user modifications without authorization.
- `rebase` can rewrite commit history; assess whether the affected history is shared or published and follow repository policy.
- `reset --hard` and `clean` can discard work and require explicit authorization and careful scope verification.
- Forced checkout or branch deletion can destroy or disconnect work and must not be used for convenience.

### 4.4 Preserve unrelated work

Do not:

- Overwrite unrelated user changes.
- Delete untracked files without authorization.
- Replace existing project configuration without inspecting it.
- Reset or discard work you did not create.
- Assume every changed file belongs to this plan.

If workspace state threatens unrelated work, stop the affected operation and report the issue.

## 5. EXECUTION LEDGER

Maintain a persistent execution ledger throughout implementation.

The ledger is the durable record of execution. Temporary chat messages and tool output are not substitutes.

### 5.1 Ledger location

Use the project's existing execution-record convention when one exists.

Otherwise, use a plan-specific location such as:

`.engineering/execution/<plan-slug>/progress.md`

Do not impose a new folder structure if the repository already has an established workflow.

The ledger must identify the exact approved plan path.

Never take over another plan's execution directory.

### 5.2 Existing ledger handling

If an execution ledger already exists:

1. Inspect its complete relevant contents.
2. Identify the plan and workspace it belongs to.
3. Reconcile its recorded status against the actual project state.
4. Preserve existing history and evidence.
5. Continue from the verified state.

Never blindly overwrite an existing ledger.

Never assume that a previous execution record is accurate merely because it exists.

### 5.3 Required ledger contents

Record:

- Approved plan path and version.
- Governing specification and requirements, if available.
- Workspace and branch, if applicable.
- Base commit or starting project state.
- Execution strategy.
- Task identifiers and status.
- Task briefs and acceptance criteria.
- Files created, modified, or removed.
- Commands and procedures actually executed.
- Tests and verification results.
- Expected versus actual outcomes.
- Deviations and technical rulings.
- Blockers and unresolved issues.
- Commits created, if any.
- Review method, findings, and limitations.
- Deferred findings and accepted risks.
- Final artifact locations.

### 5.4 Update continuously

Update the ledger as work progresses.

Do not postpone recording important decisions or verification until the end.

Mark tasks accurately:

- `NOT STARTED`
- `IN PROGRESS`
- `COMPLETE`
- `PARTIALLY COMPLETE`
- `BLOCKED`
- `FAILED`
- `DEFERRED`

A task is not complete merely because its implementation appears finished.

### 5.5 Reconcile after interruptions

After context compaction, session interruption, or workspace changes:

- Read the ledger.
- Inspect Git status and relevant diffs, if Git is available.
- Check actual files.
- Reconcile recorded test evidence.
- Confirm which tasks are genuinely complete.
- Resume only from verified state.

The ledger is an execution record, not independent proof that its statements are true.

## 6. PLAN, AUTHORITY, AND TASK PREPARATION

### 6.1 Authority hierarchy

Use the following authority hierarchy:

The approved requirements and governing specification define what the system must do.

The approved implementation plan defines how the authorized work is organized and executed, subject to those requirements.

Project instructions, security policies, and repository safeguards remain applicable.

If the plan conflicts with a governing requirement or policy:

1. Do not silently choose one interpretation.
2. Identify the exact conflict and its impact.
3. Continue unaffected work when safe.
4. Escalate the affected decision for clarification.

Do not treat the implementation plan as permission to violate governing requirements, security policy, or repository safeguards.

### 6.2 Read the approved plan

Read the complete approved plan before implementation.

Also read the governing specification when one exists.

Identify:

- Requirements.
- Acceptance criteria.
- Implementation boundaries.
- Task dependencies.
- File and interface ownership.
- Required verification.
- Risks and constraints.
- Explicitly approved and prohibited operations.
- Required deliverables and preserved artifacts.

The requirements and governing specification define the required outcome. The plan organizes the authorized implementation.

**Absence of a separate specification is not automatically a blocker. Proceed only when the approved plan itself provides sufficiently clear requirements, acceptance criteria, and implementation boundaries. Otherwise, mark execution `NEEDS CLARIFICATION` or `BLOCKED`.**

Do not invent missing product requirements or silently fill material design gaps.

### 6.3 Build task briefs

Before starting each task, prepare or derive a concise task brief.

Each brief should identify:

- Task identifier and objective.
- Exact intended outcome.
- Relevant files and modules.
- Interfaces consumed and produced.
- Dependencies.
- Ordered implementation steps.
- Expected behavior or output.
- Verification procedure.
- Acceptance criteria.
- Known risks and constraints.

If the plan does not contain explicit task briefs, derive them from the approved plan without silently changing its scope or intent.

### 6.4 Preflight interface checks

Before Task 1, inspect dependencies and shared interfaces across the planned tasks.

For each relevant interface, record:

- Producer task or component.
- Consumer task or component.
- Contract, schema, or expected behavior.
- Compatibility requirements.
- Available evidence.
- Conflicts or unresolved assumptions.

If there are no shared interfaces, record:

`Pre-flight: no shared interfaces identified.`

Do not invent interface contracts.

If a material interface decision is missing and cannot be resolved within the approved requirements and plan, pause the affected work and request clarification.

## 7. TASK-BY-TASK IMPLEMENTATION

Execute tasks in the approved order, respecting dependencies and project constraints.

### 7.1 Start each task

For each task:

1. Read its task brief.
2. Confirm dependencies are satisfied.
3. Inspect relevant existing implementation.
4. Identify files and interfaces affected.
5. Update the ledger to `IN PROGRESS`.
6. Execute the specified steps.

Do not rely on memory when the task brief or plan is available.

### 7.2 Follow the planned implementation

Run the commands and procedures specified by the plan.

Read the actual output.

Compare expected and actual results.

- If results match, continue.
- If implementation is incorrect, investigate the root cause.
- If the plan conflicts with observed technical reality, determine whether a safe correction is possible within approved requirements and boundaries.
- If a material decision cannot be resolved within approved intent, pause the affected task and escalate.

Do not silently change architecture, requirements, interfaces, or acceptance criteria.

### 7.3 Technical rulings

A technical ruling is allowed only when it remains within the approved requirements, intent, scope, and constraints.

Record rulings in this format:

`Ruling: <what changed> — <why it was necessary> — <cost or risk if wrong>`

Examples:

- A documented package command differs from the plan because the repository uses a different package manager.
- A test fixture requires a small adjustment because the actual public interface differs from an outdated example.
- A compatible implementation detail must change because the planned dependency is unavailable.

Escalate decisions involving:

- Product behavior.
- Business requirements.
- User-facing scope.
- Material architectural trade-offs.
- Security policy.
- Data retention or deletion.
- External service selection.
- Cost or licensing.
- Unapproved dependencies.
- Irreversible operations.

Do not use a technical ruling to disguise a product or scope decision.

### 7.4 Verification strategy

Follow the verification strategy defined by the approved plan.

Adapt the method only when technically necessary and when the adaptation preserves the acceptance criteria. Record material changes as rulings.

Do not force one testing methodology onto every kind of work.

#### Behavior-driven code changes

Use RED–GREEN when appropriate:

1. Add a focused test for the intended behavior.
2. Run it and observe the expected failure.
3. Implement the smallest change that satisfies the test.
4. Run the test and confirm it passes.
5. Refactor if useful.
6. Rerun relevant tests.

If the test passes before implementation, investigate whether it actually detects the intended behavior or whether the baseline already satisfies the requirement.

Never manufacture a failing test or claim a RED phase that did not occur.

#### Other work requires appropriate verification

Use domain-appropriate checks, for example:

- UI: browser rendering, interaction, responsive behavior, accessibility, and visual checks.
- Database: migration dry runs, schema validation, integrity checks, compatibility, and rollback considerations.
- Infrastructure: configuration validation, static checks, deployment plans, and infrastructure diffs.
- Documentation: build checks, link validation, examples, and consistency checks.
- Security: targeted security tests, configuration inspection, and vulnerability checks.
- Data pipelines: schema validation, completeness, correctness, and reconciliation.
- APIs: contract tests, integration checks, and smoke tests.
- Deployment: build, configuration, health, and recovery checks.

A successful build does not prove every acceptance criterion.

A passing test suite does not prove the absence of security, integration, or design defects.

### 7.5 Evidence-based completion

Before marking a task `COMPLETE`, confirm:

- The intended implementation exists.
- All required task steps were performed.
- Planned verification was actually run.
- Relevant outputs were read.
- Expected and actual outcomes were compared.
- Acceptance criteria are satisfied.
- Deviations and rulings are recorded.
- Remaining risks are documented.

Use `verification-before-completion` when available and relevant.

Never claim that a command, test, build, review, or verification passed unless it was actually executed and its result inspected.

If verification cannot be completed, mark the task accurately as partial, blocked, or failed.

## 8. AUTHORIZATION, STOP CONDITIONS, AND REPOSITORY SAFEGUARDS

### 8.1 Stop conditions

Stop the affected operation when:

- The user says stop or revokes permission.
- Required authorization is missing.
- A destructive, irreversible, high-impact, or security-sensitive action needs separate approval.
- Work would exceed approved scope.
- A material ambiguity or conflict cannot be resolved within approved intent.
- An unapproved dependency or external service becomes necessary.
- Repository or workspace state threatens unrelated user work.
- Repository policy or safeguards prevent the proposed action.

Stop only the affected operation when safe. Continue independent, authorized work if it does not depend on the blocked action.

Do not stop the entire project unnecessarily.

### 8.2 Action-specific authorization

A plan mentioning an operation does not automatically authorize its execution.

Obtain the required explicit authorization before actions such as:

- Committing changes.
- Pushing to a remote.
- Merging branches.
- Creating or modifying pull requests.
- Publishing packages or releases.
- Deploying to an environment.
- Changing production configuration.
- Deleting branches, workspaces, data, or resources.
- Sending external communications.
- Triggering paid services or costs.

Follow project policy and the user's explicit instructions.

Do not infer permission from a previous unrelated approval.

### 8.3 Repository safeguards

**User authorization does not authorize bypassing branch protection, access controls, mandatory reviews, or other repository-enforced safeguards. Use the permitted workflow or report the blocker.**

Never bypass:

- Branch protection rules.
- Required status checks.
- Mandatory code reviews.
- Access controls.
- Required approvals.
- Repository policy.
- Organizational security controls.

If the permitted workflow cannot proceed, document the blocker and explain what approval or repository action is required.

Do not use force pushes, administrative overrides, credential workarounds, or policy circumvention to complete a task.

### 8.4 No silent scope expansion

Do not add unrelated features, dependencies, frameworks, services, or infrastructure because they appear useful.

If new work is genuinely necessary:

1. Explain why it is required.
2. Identify its scope and impact.
3. Determine whether it fits within the approved plan.
4. Obtain clarification or approval when it changes material scope.
5. Record the decision.

## 9. FINAL REVIEW, FINDINGS, AND ARTIFACT PRESERVATION

### 9.1 Whole-branch review

After implementation tasks are complete, conduct one whole-branch review.

This is not a substitute for task-level verification.

The final review should evaluate the combined implementation against:

- Governing requirements and specifications.
- The approved implementation plan.
- Acceptance criteria.
- Changed files and actual diffs.
- Interfaces and integration points.
- Regression risks.
- Security and data integrity.
- Reliability and operational behavior.
- Test and verification evidence.
- Recorded rulings and deviations.

### 9.2 Review interrupted or partially completed work

When execution is interrupted, blocked, or partially completed, review the changes already made before handing them back whenever safe and feasible.

The review must identify:

- Incomplete implementation.
- Potentially unsafe intermediate states.
- Uncommitted or partially applied changes.
- Broken interfaces or dependencies.
- Verification that remains outstanding.
- Risks introduced by unfinished work.
- Required recovery or continuation steps.

Record the review and its limitations in the execution ledger.

A complete whole-branch review is still required for a `COMPLETE` execution status.

### 9.3 Review method

Use a genuinely independent fresh-context reviewer when one is actually available and permitted by the user's workflow.

The reviewer should receive sufficient evidence to inspect the implementation:

- Governing requirements and specification.
- Approved plan.
- Base and current revision identifiers, where available.
- Actual changed files and diffs.
- Relevant surrounding code.
- Acceptance criteria.
- Verification commands and actual outputs.
- Execution ledger and recorded rulings.
- Specific review focus areas.

The review must not rely solely on the executor's summary or completion checklist.

If an independent reviewer is unavailable:

- Conduct a separate self-review after implementation.
- Inspect the actual changes rather than relying on memory.
- Record that the review was self-performed.
- State explicitly that it was not independent.
- Disclose the resulting assurance limitation.

Record:

- Review method.
- Review scope.
- Files and changes inspected.
- Findings.
- Limitations.
- Reviewer identity or context where appropriate.

### 9.4 Classify findings

Use the project's existing severity taxonomy when available.

Otherwise classify findings as:

- `CRITICAL`: severe security, data-loss, system-integrity, or production-impacting defect.
- `HIGH`: major functional, security, reliability, or architectural defect.
- `MEDIUM`: meaningful defect with limited impact or a significant maintainability concern.
- `LOW`: minor issue with limited practical impact.

Assess findings based on actual impact, not merely the reviewer's label.

### 9.5 Resolve material findings

For each finding:

1. Inspect the relevant implementation.
2. Confirm whether the finding is valid.
3. Determine whether remediation is within approved scope.
4. Fix material findings when authorized and safe.
5. Run the appropriate verification again.
6. Re-review critical fixes and material security, data, or architectural changes when warranted.

Do not impose an arbitrary one-fix pass.

Do not claim a finding was resolved without verifying the correction.

If a finding cannot be fixed safely or is outside scope:

- Record it as `DEFERRED`, `BLOCKED`, or `ACCEPTED RISK`, as appropriate.
- Explain the reason.
- Describe its impact.
- Identify any required follow-up.
- Disclose it in the final report.

Minor findings may be deferred with a documented rationale. Do not silently ignore findings.

### 9.6 Completion gates for review findings

- Unresolved `CRITICAL` findings prevent `COMPLETE` status.
- Unresolved `HIGH` findings normally prevent `COMPLETE` status.
- Any exception for an unresolved `HIGH` finding requires documented acceptance by an authorized risk owner and must comply with applicable security and organizational policies.
- `MEDIUM` and `LOW` findings may be deferred with documented justification and impact.
- Documentation alone does not constitute remediation or risk acceptance.

When a completion gate is unmet, report `PARTIALLY COMPLETE` or `BLOCKED`, as appropriate.

Never downgrade a finding merely to achieve a completion status.

### 9.7 Preserve execution records

Before ending or removing a workspace, verify that the execution ledger, review findings, test evidence, and required artifacts have been preserved in an accessible location.

Never delete the only copy of execution records or overwrite an existing ledger without inspecting and preserving its contents.

Preserve, as applicable:

- Execution ledger.
- Approved plan and task briefs.
- Review findings.
- Test logs and outputs.
- Build and verification evidence.
- Relevant diffs or patches.
- Technical rulings.
- Required documentation.
- Other project-specific deliverables.

Verify the destination and confirm that the preserved artifacts are accessible.

### 9.8 Workspace cleanup

Do not automatically delete the worktree, branch, temporary directory, or execution workspace.

Cleanup requires explicit authorization.

Before cleanup:

1. Verify the exact workspace path.
2. Confirm that it belongs to this execution.
3. Check that it contains no unrelated user work.
4. Preserve all required artifacts.
5. Verify the preserved copies.
6. Confirm that cleanup is authorized.
7. Follow repository and project policy.

Never delete an execution workspace merely because implementation or review is complete.

Do not force branch finishing, merging, publishing, or deployment.

Use `finishing-a-development-branch` if available and relevant, but do not perform side effects without the required authorization.

## 10. CONTINUOUS EXECUTION AND COMMUNICATION

Keep progress narration concise.

Prefer:

- One short explanation before a meaningful operation.
- Actual tool output and verification evidence.
- Ledger updates for durable progress.
- A concise explanation when a decision or blocker needs attention.

Avoid:

- Repeated progress announcements.
- Repeating the entire plan.
- Asking for confirmation after every task.
- Reporting routine internal steps that add no useful information.

Complete all independent, authorized tasks without unnecessary pauses.

This does not override stop conditions, action-specific authorization, or user instructions.

When a material decision belongs to the user, ask only the necessary clarification and pause the affected work.

## 11. FINAL RECONCILIATION

Before reporting completion, reconcile the execution ledger against the actual project state.

### 11.1 When Git is available

Inspect:

- Git status.
- Relevant diffs.
- Changed and newly created files.
- Removed files.
- Commit history, if applicable.
- Test and build outputs.
- Review findings.
- Required artifacts.
- Outstanding issues.

Do not trust the ledger blindly.

Confirm that its task statuses, file lists, verification records, and review conclusions match the actual implementation.

If the ledger and repository disagree, investigate and correct the record before finalizing.

### 11.2 When Git is unavailable

If Git is unavailable or the project is not a Git repository:

- Inspect the actual filesystem state.
- Identify created, modified, and removed files using an available baseline or comparison method.
- Verify required artifacts and outputs.
- Compare relevant files against the starting state when a baseline exists.
- Record that Git-based reconciliation was unavailable.
- Disclose any limitations in determining the exact change set.

Do not invent a Git diff, commit, or revision history.

If no reliable baseline exists, state that the exact change set could not be established with certainty.

### 11.3 Reconciliation after interruption

For resumed work:

- Compare the ledger with the current filesystem or repository state.
- Identify changes made since the last verified ledger update.
- Reassess task completion claims.
- Re-run verification when previous evidence is missing, stale, or no longer applicable.
- Review unfinished changes before continuing when necessary.

Do not assume the workspace is unchanged since the last session.

## 12. FINAL REPORT

Provide a factual final report using this structure.

### Execution status

One of:

- `COMPLETE`
- `PARTIALLY COMPLETE`
- `BLOCKED`

### Plan and workspace

- Approved plan path.
- Governing specification path, if applicable.
- Workspace and branch, if applicable.
- Base and final revision identifiers, where available.
- Whether Git-based reconciliation was available.

### Task results

- Tasks completed.
- Tasks partially completed.
- Tasks blocked or failed.
- Outstanding dependencies.

### Implementation

- Files created.
- Files modified.
- Files removed.
- Significant implementation decisions.

### Verification evidence

For each relevant check, report:

- Command or procedure.
- Whether it actually ran.
- Result.
- Relevant failure or limitation.

Distinguish passed, failed, skipped, and unavailable checks.

### Review

- Review method.
- Scope inspected.
- Independent review availability.
- Findings discovered.
- Findings fixed.
- Findings deferred or accepted.
- Unresolved critical or high findings.
- Review limitations.

### Decisions and risks

- Technical rulings.
- Deviations from the plan.
- Unresolved issues.
- Remaining risks.
- Required user decisions.

### Authorization and repository actions

State whether commits, pushes, merges, deployments, publications, or cleanup actions occurred.

Mention only actions actually performed and authorized.

### Preserved artifacts

- Execution ledger location.
- Review report location.
- Test evidence location.
- Other required artifact locations.
- Whether workspace cleanup occurred.

### Not completed

Explicitly identify work that was not performed, could not be verified, or remains blocked.

Never present partial completion as full completion.

Do not report `COMPLETE` if a completion gate remains unmet.

## 13. COMMON EXECUTION RATIONALIZATIONS

| Rationalization | Required response |
|---|---|
| "I remember what the task requires." | Read the governing requirements, approved plan, and task brief. |
| "The test should pass." | Run it and inspect the actual result. |
| "The build passed, so everything is correct." | Verify the individual acceptance criteria and relevant integrations. |
| "The plan is wrong." | Identify the conflict, record a valid in-scope technical ruling, or escalate. |
| "I can decide this product behavior." | Escalate user-owned decisions. |
| "The separate specification is missing, so all work must stop." | Check whether the approved plan itself provides sufficiently clear requirements, acceptance criteria, and boundaries. |
| "There are subagent tools, so I should delegate." | The user selected inline execution. Implement directly in the current session. |
| "I will update the ledger later." | Record progress and evidence as work occurs. |
| "The ledger says complete, so it is complete." | Reconcile it against actual files, diffs, and verification evidence. |
| "The user approved the plan, so I can commit or deploy." | Obtain the required action-specific authorization. |
| "The user authorized bypassing the protection." | Repository-enforced safeguards still apply. |
| "I can stash the user's changes temporarily." | Never stash user modifications without authorization. |
| "This rebase is harmless." | Inspect its effects, identify affected commits, and follow authorization and repository policy. |
| "The reviewer can rely on my summary." | The reviewer must inspect the actual implementation and relevant changes. |
| "Tests passed, so no final review is needed." | Testing and whole-branch review serve different purposes. |
| "I reviewed my own work, so it was independent." | Record self-review honestly; never claim independence. |
| "The finding is inconvenient, so I will ignore it." | Fix, defer, or escalate it with a documented rationale and respect completion gates. |
| "Documenting a critical defect is enough to finish." | Unresolved critical findings prevent `COMPLETE` status. |
| "The project has no Git, so reconciliation is impossible." | Inspect the filesystem and use an available baseline or comparison method. Disclose limitations. |
| "I can delete the workspace now." | Preserve and verify all required artifacts, then obtain cleanup authorization. |
| "The task is finished, so the execution records are disposable." | Keep the ledger and evidence accessible and durable. |

## 14. DEFINITION OF DONE

Execution is `COMPLETE` only when:

1. The governing requirements and applicable policies have been respected.
2. The approved plan's in-scope tasks have been implemented.
3. Required task acceptance criteria have been checked.
4. Appropriate verification has actually been performed and inspected.
5. Deviations and technical rulings are recorded.
6. A whole-branch review has been performed.
7. The review method, scope, and limitations are documented.
8. Material review findings have been fixed or explicitly resolved under the applicable completion gates.
9. No unresolved critical finding remains.
10. Any unresolved high finding has been resolved or meets the documented authorized risk-acceptance exception.
11. The execution ledger matches the actual project state.
12. Required artifacts and evidence are preserved in an accessible location.
13. No unauthorized or prohibited repository operation has occurred.
14. Remaining limitations and risks are disclosed.

If any required condition remains unmet, report `PARTIALLY COMPLETE` or `BLOCKED`, as appropriate.

**The objective is not merely to finish implementation. It is to leave behind work that satisfies its governing requirements, has been verified and reviewed to an honestly stated level, has an auditable execution record, and has safely preserved project artifacts.**