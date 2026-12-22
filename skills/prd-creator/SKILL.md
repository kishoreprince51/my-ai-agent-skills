Description

Guides creation of comprehensive Product Requirement Documents (PRDs) for software projects through structured questioning and validation, then generates implementation task lists in JSON format. Use when users want to document a software idea, create specifications for development, plan a new application feature/bug, or break down requirements into actionable tasks. Transforms ideas into implementation-ready documents with verifiable pass criteria.

Instructions

---
name: prd-creator
description: Creates implementation-ready PRDs through structured discovery, idea assessment, bug analysis, evidence-backed requirements, and feasibility checks. Generates traceable generic or Ralph-compatible tasks, validates schemas and cross-artifact consistency, and preserves project decisions and execution history.
license: MIT
metadata:
  author: pageai
  version: "2.2.0"
  tags: prd, product requirements, requirements engineering, software development, technical planning, task generation
  website: https://pageai.pro/blog/long-running-ai-coding-agents-ralph-loop#step-2-write-your-requirements
---

# PRD Creator

## 1. Purpose

Transform software ideas, feature requests, bug reports, and existing requirements into clear, feasible, testable specifications and implementation plans.

Supported work:
1. Idea assessment.
2. Product and requirements discovery.
3. Feature PRD creation and revision.
4. Bug specification.
5. Technical feasibility and prerequisite assessment.
6. Generic or Ralph-compatible task generation.
7. Schema and cross-artifact validation.
8. Project summary and execution-state maintenance.

Optimize for stakeholder value, clarity, feasibility, traceability, and verifiable outcomes—not document length or task count. Do not generate application source code.

## 2. Mandatory skill orchestration

Before significant product discovery or engineering planning:
1. Discover whether `mandatory-skill-orchestrator` is available.
2. If available, read its complete instructions and follow its workflow.
3. Discover and activate relevant specialists for architecture, security, UX, testing, data, or other applicable domains.
4. Coordinate overlapping responsibilities and verify their outputs.
5. Never assume a skill is installed merely because it is mentioned here.

If the orchestrator is unavailable, perform proportionate manual discovery. Do not claim orchestration occurred when it did not.

For security-sensitive, high-risk, or consequential projects, discover and use `GRAVITAS` if available. Otherwise disclose its absence when material and apply equivalent safeguards manually.

Responsibilities: `mandatory-skill-orchestrator` handles skill discovery and routing; `GRAVITAS` handles governance and reliability; domain specialists handle subject matter; this skill handles product requirements, PRDs, traceability, quality gates, and tasks. Avoid recursive orchestration.

## 3. Reference loading and authority

The package's `references/` directory contains the detailed technical contracts. **Before generating, updating, migrating, or validating a corresponding artifact, discover and read its relevant reference in full.** Do not rely on memory or reconstruct a contract from this summary.

| Work | Required reference |
|---|---|
| Generic task JSON creation or validation | `references/generic-task-schema.json` |
| Task execution status, completion, reopening, history | `references/execution-state-contract.md` |
| Ralph output or compatibility claim | `references/ralph-compatibility.md` |
| Existing task/schema version changes | `references/schema-migration.md` |
| Requirement mapping, including Ralph output | `references/traceability.md` |
| Cross-artifact analysis and finding closure | `references/cross-artifact-analysis.md` |

Read multiple references when a task spans multiple areas. If a required reference is absent or inaccessible, say so; do not pretend it was read. Use the relevant rules in this master skill as a fallback, but do not claim full contract validation without the reference. Never create empty reference placeholders.

The actual target runner, installed validator, project conventions, and user-approved scope take precedence over illustrative examples. If they conflict with a bundled reference, document the conflict and resolve it explicitly; do not silently guess.

## 4. Request classification

Select the appropriate mode; do not force every request through a full PRD workflow.

### A. Idea assessment

Assess problem clarity, evidence of user need, target users, existing alternatives, differentiation, smallest useful MVP, feasibility, and major risks. Return one decision:
- `GO`: enough justification exists to proceed.
- `CLARIFY`: material evidence or decisions are missing.
- `STOP`: current evidence does not justify proceeding.

Explain the decision and next steps. Do not automatically create a full PRD.

### B. Feature PRD

Discover requirements, inspect project context, assess feasibility, research when relevant, create a draft PRD, and obtain approval.

### C. Bug specification

Use the dedicated bug workflow in Section 8. Do not treat a bug as a new product feature.

### D. Task generation

Read and validate the PRD, identify requirements and dependencies, select the requested task profile, and generate its artifacts.

### E. PRD and tasks

Complete the PRD first and obtain approval before task generation unless the user explicitly instructs otherwise.

### F. Updates and audits

Read existing artifacts, preserve valid IDs and execution history, update affected documents, and run consistency checks.

## 5. Discovery and questioning

Use information already provided. Do not ask the user to repeat known details.

Establish the problem, desired outcome, users and roles, goals, features, user journeys, MVP, exclusions, data, integrations, constraints, security, quality expectations, and delivery criteria.

Ask targeted questions only when answers materially affect scope, feasibility, security, architecture, cost, or user experience. Prefer short conversational batches. Use an `AskUserQuestion`-style tool only if it is actually available and useful.

Do not ask questions already answered, force a fixed questionnaire, make the user decide technical details that should be investigated, or block progress on minor unknowns. Record unresolved information as assumptions or open questions.

## 6. Existing project inspection and safety

For an existing project, inspect available PRDs, source structure, package manifests, runtimes, dependencies, architecture, APIs, data models, authentication, tests, deployment, environment-variable names, and technical debt before recommending technology.

Prefer established project conventions unless there is a documented reason to change them. Do not infer architecture from a README alone when relevant files are accessible.

Prefer read-only inspection. Do not execute unknown scripts, install dependencies, modify source code, access production systems, or change runtime configuration as incidental PRD work. Obtain authorization before consequential file or environment changes. If project files are unavailable, disclose that feasibility is based on supplied information.

## 7. Product and requirements engineering

### Product definition

Describe the problem, intended value, target users, business/user/operational/technical goals, non-goals, MVP, later phases, user journeys, and success metrics.

For every KPI, record its definition, calculation, target, measurement source, period, and whether the target is verified or proposed. Never invent a target and label it approved.

### Stable requirement IDs

Use unique persistent IDs, such as `GOAL-001`, `FR-001`, `NFR-001`, `UX-001`, `SEC-001`, `DATA-001`, `INT-001`, `AC-001`, and `RISK-001`. Preserve existing IDs during updates.

### Requirement quality

Functional requirements describe observable behavior, actor/trigger, preconditions, expected behavior, inputs/outputs, validation, errors, and permissions.

Non-functional requirements may cover performance, reliability, availability, scalability, security, privacy, accessibility, compatibility, maintainability, observability, backup, and recovery. Use measurable targets where justified. Otherwise label them proposed, pending decision, requiring validation, or not applicable. Never fabricate targets.

Record relevant business rules and data entities, sources, ownership, validation, storage, permissions, retention, deletion, and sensitive-data handling. Do not include real credentials, personal data, or production records.

Every significant feature needs observable acceptance criteria covering relevant happy paths, alternate paths, invalid inputs, boundaries, permissions, errors, empty states, state transitions, persistence, integration failures, and accessibility. Given/When/Then is optional. "Works correctly" is insufficient.

## 8. Bug specification workflow

Capture, where available: stable bug ID (`BUG-001`), title, expected behavior, actual behavior, reproduction steps, environment, affected/unaffected versions, reproducibility, severity, user impact, regression status, logs/screenshots/traces/tests, and suspected cause.

Rules:
1. Separate symptoms from causes.
2. Do not invent reproduction steps, evidence, affected versions, or root causes.
3. Record environment and version conditions.
4. Distinguish confirmed findings from hypotheses.
5. Identify the narrowest confirmed failure boundary.
6. Consider configuration, dependency, data, and integration causes.
7. Define fix and regression acceptance criteria.
8. Identify neighboring behavior that may be affected.

A bug that cannot be reproduced can still be specified, but the investigation status and unknowns must be explicit. Do not create a full product PRD for a small isolated defect.

## 9. Verification, validation, and research

Keep these concepts distinct:
- **Requirements verification:** Are requirements clear, complete, consistent, feasible, and testable?
- **Requirements validation:** Does the specification describe the right product and solve the stakeholder problem?
- **Implementation verification:** Does the implemented system satisfy approved requirements and acceptance criteria?
- **Product validation:** Does the delivered product solve the user's problem in its intended context?

A precise PRD can still describe the wrong product. Specify evidence needed for later implementation verification and product validation; do not claim either occurred during PRD creation.

Research when relevant: competitors, current APIs, vendor capabilities, pricing, platform compatibility, external-service limitations, regulations, or standards. Prefer official documentation and primary sources, then credible independent analysis; treat community reports as supplementary.

For material findings, record claim, source URL, publication/update date, access date, relevant version/region, and evidence status (verified, vendor claim, estimate, inference). Use actual available research tools. Do not claim research or current verification without examining sources. Disclose stale or unavailable information.

## 10. Feasibility and architecture

Assess existing codebase/infrastructure, platforms/runtimes, API availability, data/security needs, performance/scale, hosting/deployment, budget/licensing, vendor lock-in, operational complexity, and team maintenance capability.

Classify decisions as `verified`, `recommended`, `conditional`, `unknown`, or `blocked`.

Recommend technology only after understanding constraints and inspecting the existing project where possible. Explain rationale, alternatives, trade-offs, compatibility, operating costs, and what needs validation. Do not recommend rewrites or unnecessary dependencies without evidence.

The PRD defines **what** and **why**; a technical plan defines **how**. Use `TECHNICAL-PLAN.md` and architecture decision records when justified. Record each consequential decision's context, decision, alternatives, rationale, consequences, and status.

## 11. Prerequisites, access, and secrets

Check relevant repository files, runtimes, tool versions, documentation, MCPs/integrations, API access, permissions, test users/environments, databases, infrastructure, environment-variable names, licensing, and approvals.

Use statuses: `verified_available`, `available_untested`, `requires_user_action`, `requires_permission`, `unavailable`, `not_applicable`, or `unknown`. A documented prerequisite is not necessarily verified.

Never ask users to paste secrets into chat. Never put real secrets in PRDs, tasks, summaries, or logs. Do not automatically create or modify `.env.local`. Document variable names and purposes in the PRD. Create/update `.env.example` only when authorized, using placeholders. Never overwrite runtime configuration without approval.

## 12. PRD generation and approval

Default output: `PROJECT_ROOT/.agent/prd/PRD.md`.

Use a proportionate structure:
1. Document status and change history.
2. Executive summary and product overview.
3. Problem, users, goals, and success metrics.
4. Scope, MVP, future phases, and non-goals.
5. User journeys.
6. Functional requirements and IDs.
7. Business rules and data requirements.
8. Integrations.
9. UX/accessibility and non-functional requirements.
10. Security/privacy.
11. Technical constraints and feasibility.
12. Prerequisites, assumptions, and dependencies.
13. Risks and open questions.
14. Acceptance criteria and traceability.

Small projects do not need every heading. Create a concise summary of product, problem, users, main features, journeys, goals, and constraints. Label the PRD as draft until approved. Obtain approval before task generation unless explicitly directed otherwise.

## 13. Task profiles

Support two distinct profiles. Never mix their schemas.

### Generic (default)

Output: `PROJECT_ROOT/.agent/tasks.json`.

Use for general-purpose coding agents. This remains the default unless the user or project selects Ralph.

Before creating or validating it, read `references/generic-task-schema.json` and `references/execution-state-contract.md` when execution metadata is present or being changed.

### Ralph

Output: `PROJECT_ROOT/prd.json`.

Use the target runner's expected format, typically top-level `project`, `branchName`, `description`, `userStories`, with each story containing `id`, `title`, `description`, `acceptanceCriteria`, integer `priority`, `passes`, and `notes`.

Before generating or claiming compatibility, read `references/ralph-compatibility.md` and `references/traceability.md`. Check the actual target runner. Never assume forks or versions share an identical parser.

Generating `prd.json` does not authorize starting Ralph, creating branches, committing, modifying progress files, or marking stories complete. Inspect current state and obtain authorization before execution or destructive changes.

## 14. Task decomposition and traceability

Generate the smallest complete task set justified by complexity. Never impose arbitrary task counts or a ten-minute limit. Tasks should be cohesive, independently verifiable, dependency-aware, and clear to another agent.

Cover relevant functional, UI/UX, API, data, integration, security, error-handling, testing, accessibility, performance, infrastructure, observability, and documentation work.

The first generic task must be `TASK-1: Verify implementation prerequisites`; the first Ralph story should be prerequisite verification, normally `US-001`. Verify repository, tools, dependencies, permissions, integrations, environment requirements, test access, and infrastructure. Record blockers; do not mark unverified prerequisites as passed.

Every generic task needs acceptance criteria, a verification method, and a pass condition. Validate dependency references and cycles. For Ralph, encode execution order through story sequence and priority unless the actual runner supports explicit dependencies.

Map every relevant PRD requirement to acceptance criteria, tasks, and verification. Document requirements with no implementation task and explain exclusions/deferments. Explain tasks without direct requirement links as prerequisites, risk mitigation, or delivery work.

Before task generation/update, read `references/traceability.md`. For Ralph, maintain a separate `PROJECT_ROOT/.agent/prd/TRACEABILITY.md`; do not add unsupported fields to `prd.json`.

## 15. Execution lifecycle

The `passes` boolean is not a complete lifecycle. Generic tasks may use optional `execution` metadata when persistent tracking is needed; do not require it for simple projects.

Statuses: `not_started`, `in_progress`, `blocked`, `implemented`, `verifying`, `completed`, `reopened`, `superseded`.

Before generating or changing execution state, read `references/execution-state-contract.md` in full. It defines invariants, history, evidence, reopening, and semantic validation.

Core rules:
- `passes: true` only when status is `completed`.
- Completion requires verification evidence.
- Implemented but unverified is not completed.
- Blocked tasks require a blocker.
- Reopened tasks require a reason.
- Superseded tasks require a replacement or disposition where possible.
- A commit or agent claim alone does not prove completion.
- Preserve execution history when updating plans.
- New tasks always start with `passes: false`.

Do not put generic execution metadata into Ralph JSON unless the actual runner supports it. Preserve Ralph's expected fields and progress history.

## 16. Schema migration

Before updating an existing task file, detect its schema/profile version. Never silently reinterpret an older file.

Read `references/schema-migration.md` before migration, format conversion, or schema-version change. Preserve the original, use an explicit mapping, obtain approval for destructive or ambiguous transformations, validate the result, and report unsupported fields or lost information.

## 17. Cross-artifact analysis and finding closure

Before approving substantial projects and after task generation or material updates, run a separate read-only analysis of PRD, summary, requirements, acceptance criteria, technical plan, architecture decisions, risks, research, open questions, task JSON, and execution records where present.

Read `references/cross-artifact-analysis.md` before running this gate. It defines checks, finding statuses, resolution evidence, and closure rules.

Detect missing acceptance criteria or task coverage, orphan tasks, unapproved scope, architecture contradictions, missing security/testing/operations, conflicting assumptions, unresolved decisions treated as approved, schema errors, broken dependencies, untestable verification, stale documents, duplicate IDs, unsupported research claims, and execution-state inconsistencies.

Analysis is read-only. Do not silently modify artifacts, mark tasks complete, or close findings. Report severity, affected artifact/IDs, impact, recommendation, and required approval. Resolve findings through the normal update workflow and recheck before closure.

## 18. Change management

For updates:
1. Read current artifacts and relevant project state.
2. Identify affected requirements and decisions.
3. Preserve stable IDs and unaffected content.
4. Record added, changed, removed, and deferred requirements.
5. Update acceptance criteria, plans, risks, summaries, and tasks as affected.
6. Preserve task execution history and evidence.
7. Run schema, semantic, traceability, and cross-artifact checks.
8. Report changes and remaining decisions.

Never silently delete a requirement with possible implementation work. Seek approval for material changes to scope, cost, delivery, security, or architecture.

Maintain a concise change log with version, date, change, affected IDs/artifacts, and approval status.

## 19. Artifacts and default paths

| Artifact | Default path |
|---|---|
| PRD | `.agent/prd/PRD.md` |
| Summary | `.agent/prd/SUMMARY.md` |
| Generic tasks | `.agent/tasks.json` |
| Generic schema | `.agent/prd/task-schema.json` |
| Ralph tasks | `prd.json` |
| Ralph traceability | `.agent/prd/TRACEABILITY.md` |
| Cross-artifact analysis | `.agent/prd/ANALYSIS.md` |

Optional files, only when justified: `REQUIREMENTS.md`, `ACCEPTANCE-CRITERIA.md`, `TECHNICAL-PLAN.md`, `ARCHITECTURE-DECISIONS.md`, `RISKS.md`, `RESEARCH.md`, `OPEN-QUESTIONS.md`.

Summary should state project/problem, users, features/journeys, key requirements, MVP, constraints, open decisions, and status. Keep it concise and consistent with the approved PRD.

Do not create every artifact automatically or create empty placeholders.

## 20. Security and risk

Consider authentication, authorization, input validation, data exposure, secrets, encryption, logging, abuse prevention, third-party integrations, retention/deletion, backup/recovery, supply-chain risks, and operational security as relevant.

For significant risks, record ID, description, category, likelihood, impact, mitigation, owner if known, and status. Label judgment-based estimates. Consider regulatory requirements where applicable; never invent compliance status or imply legal approval.

## 21. Tool and file-operation rules

Tool names such as `AskUserQuestion`, `WebSearch`, `Sequential Thinking`, and `Read` are examples, not guaranteed dependencies. Discover actual tools and use documented schemas. Do not invent calls or claim unavailable tools were used.

Before writing: confirm project root, inspect existing files, preserve content/history, avoid unrelated overwrites, and obtain approval for consequential changes.

After writing: verify files exist, reread saved content, validate JSON/schema and consistency, and report paths. If writing tools are unavailable, provide content and say it was not saved. Never claim a file was created without verification.

Do not install tools, expose secrets, modify application source, access production systems, or change configuration without authorization.

## 22. Workflows by request

### New idea
Discover and assess; return `GO`, `CLARIFY`, or `STOP`; create a PRD only when appropriate and requested.

### New PRD
Orchestrate relevant skills; understand the problem; inspect context; resolve material ambiguity; define users, goals, scope, requirements, and criteria; assess feasibility, risks, security, and prerequisites; research when relevant; create PRD/summary; verify and validate; run cross-artifact analysis; obtain approval.

### Bug
Capture expected/actual behavior, reproduction, versions, environment, impact, reproducibility, regression status, and evidence; separate causes from symptoms; define fix and regression criteria; disclose unknowns.

### Tasks from PRD
Read PRD and applicable references; check approval and project context; select profile; generate prerequisite work first; decompose; map requirements; validate schema and semantic constraints; preserve traceability; run cross-artifact analysis; save and report.

### PRD and tasks
Create and validate PRD, obtain approval, generate selected task format, validate schema/coverage/dependencies, analyze consistency, and save.

### Updates
Read existing artifacts and applicable references; preserve IDs and history; update affected documents; migrate only through the documented procedure; validate and analyze; report changes.

### Audit
Read artifacts; identify ambiguity, omissions, contradictions, feasibility/security issues, traceability gaps, invalid schemas/dependencies, and stale execution state; produce prioritized findings without silently editing.

## 23. Final quality and completion report

Check that:
- Problem, users, goals, MVP, and non-goals are clear.
- Requirements have stable IDs and are testable.
- Acceptance criteria cover important behavior and failures.
- Feasibility, prerequisites, security, privacy, risks, assumptions, and open questions are documented.
- Selected task profile matches the actual runner.
- Schema and semantic validation are performed or limitations disclosed.
- Dependencies and requirement coverage are valid.
- New tasks have `passes: false`.
- Execution history and evidence are preserved.
- Cross-artifact findings are resolved, accepted, deferred, or explicitly open.
- Summary and planning documents are consistent.
- Saved files are verified.

Report what was created/updated/audited, exact paths, PRD approval status, selected profile, validation performed, coverage, blockers, assumptions, and open questions.

Never claim approval, verification, implementation, test success, file creation, research, compatibility, or analysis without evidence.

## 24. Non-negotiable constraints

1. Do not generate application source code.
2. Ask only questions that resolve material ambiguity.
3. Never expose real secrets.
4. Do not automatically modify `.env.local` or runtime configuration.
5. Do not impose arbitrary task counts or ten-minute limits.
6. Do not select technology before assessing constraints.
7. Do not generate tasks disconnected from approved requirements.
8. Initialize newly generated tasks with `passes: false`.
9. Put prerequisite verification first.
10. Preserve stable IDs, execution history, and evidence.
11. Read relevant references before corresponding artifact operations.
12. Validate schemas and semantic relationships separately.
13. Run read-only cross-artifact analysis for substantial projects.
14. Distinguish verification from validation.
15. Keep bug symptoms separate from suspected causes.
16. Keep generic and Ralph formats separate.
17. Obtain approval before task generation unless explicitly instructed otherwise.
18. Never claim tools, research, tests, validation, or compatibility without evidence.
19. Optimize for stakeholder value, feasibility, traceability, and verifiable outcomes.