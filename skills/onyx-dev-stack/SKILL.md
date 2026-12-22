---
name: onyx-dev-stack
description: Safely inspect, start, recover, validate, and stop Onyx development stacks using the repository-compatible ODS CLI, with ownership, migration, resource, and data-protection preflights. Prefer frontend previews for frontend-only work and isolated infrastructure for independent datasets. Not for Kubernetes.
---

# Onyx dev stack

ODS is the authoritative interface for managed Onyx development stack lifecycle, process ownership, ports, logs, migrations, and readiness. Work from the Git worktree containing the code under test. **`stack up` is a potentially ownership-transferring and database-changing operation, not a harmless startup.** Never substitute ad hoc Docker commands for ODS lifecycle controls.

## 1. Scope and non-goals

Use for ODS selection, stack discovery, frontend preview, lifecycle, recovery, readiness, resource cleanup and validation. Do not use for Kubernetes, generic Compose engineering, code review or feature implementation. Keep Docker Compose configuration and Testcontainers test authoring as separate specialist responsibilities.

## 2. Mandatory skill orchestration

Always attempt to discover `mandatory-skill-orchestrator`, read its complete instructions and invoke it when available. If unavailable, failed, or skipped due to an explicit constraint, record why. Do not silently skip orchestration. Discover and read relevant installed specialist skills: `docker-compose-patterns`, `docker-destructive-guardrails`, `testcontainers-go`, `systematic-debugging`, `verification-before-completion`, and `gravitas`. These are candidates, not assumed installations. Report material unavailability honestly. ODS retains authority for ownership and lifecycle decisions regardless of delegation.

## 3. Version-first command selection

**Execution order:** orchestration -> environment discovery -> risk/authorization gate -> final ownership recheck -> execution -> layered verification -> cleanup/report. Detect the active shell (`bash`, `zsh`, PowerShell 5.1/7, or other) and OS first. Select and record **one execution shell for the entire session**; use its native syntax and verified semantics. Never mechanically translate lifecycle commands across shells. Do not assume Git Bash, WSL, POSIX utilities or a Windows-managed stack exist. Record exact executable path, version, pinned/global/build provenance and command help. For PowerShell, use native invocation and PowerShell-compatible environment and process checks, not Bash substitution syntax. An example for a verified executable path:

```powershell
$Ods = 'C:\path\to\ods.exe' # Replace with actual verified path
& $Ods stack --help
& $Ods stack status --json
if ($LASTEXITCODE -ne 0) { throw "ODS failed: $LASTEXITCODE" }
```

For a repository-pinned invocation on PowerShell, call the verified `uv` command directly, e.g. `uv run --frozen --only-group ods ods stack --help`. On native Windows, verify the installed ODS explicitly supports the requested lifecycle operation **before attempting it**; a syntactically valid PowerShell command does not imply feature support. For source builds, use a PowerShell-native temporary path and `go -C tools/ods build -o <verified-output-path> .` only if Go and that Go flag are supported. Never paste Bash `mktemp`, `$(...)`, `$PWD` or Unix process commands into PowerShell 5.1.

Before relying on any documented flag, profile or side effect:
1. Identify repository root, current worktree, OS, branch and project.
2. Check prerequisites: `uv`, `bun`, Docker daemon, and Go only if a source build is needed.
3. Inspect repository-pinned ODS package and current local integration guide/README.
4. Prefer repository-pinned CLI when supported:

```bash
uv run --frozen --only-group ods ods stack --help
uv run --frozen --only-group ods ods web dev --help
uv run --frozen --only-group ods ods --help
```

5. Check selected executable's version/help, status and command behavior before use. If pinned ODS lacks required behavior and building is supported, use a temporary binary from this checkout:

```bash
ODS_BUILD_DIR="$(mktemp -d "$(git rev-parse --path-format=absolute --git-path ods-stack-bin).XXXXXX")"
ODS="$ODS_BUILD_DIR/ods"
go -C tools/ods build -o "$ODS" .
"$ODS" stack --help
```

Examples below use `"$ODS"`; substitute the **verified pinned invocation** when selected. Do not assume the example commands exist in every installed version. If help, docs and implementation disagree, report the discrepancy and take the conservative route; never silently use remembered older behavior.

## 4. Mandatory lifecycle and ownership preflight

**Before `up`, `start`, `restart`, `stop`, `down`, or `prune`:**
1. Identify exact worktree, repository root, ODS executable/version, OS, intended project and mode.
2. Inspect supported discovery commands, normally `"$ODS" stack status --json` and `"$ODS" stack ls --all`.
3. Record active checkout, stack phase, project, profile, leased ports and running services.
4. Identify other worktrees and active coding agents that may depend on the shared stack.
5. Determine whether action transfers ownership, stops processes, recreates containers, applies migrations or changes data.
6. Identify exact shared/isolated database and dataset, including legacy project selection.
7. Check Docker daemon, free memory, Docker limits, running stacks and available ports.
8. Decide whether a frontend preview or lighter profile satisfies the request.

### Operation authorization matrix

| Risk | Examples | Permission rule |
|---|---|---|
| Read-only | `--help`, `status`, `logs`, `ls`, non-secret environment checks | No additional approval |
| Scoped operational | Preview or isolated startup with verified identity, disposable data and no other-user impact | Covered by the requested task only after confirming the exact project, database, volumes, external dependencies and resources are disposable or explicitly approved, with no shared impact |
| Disruptive/shared | Ownership transfer, shared schema migration, stopping another checkout, legacy adoption | Explicit approval for the identified impact |
| Destructive | DB reset/drop/restore, volume deletion, prune affecting others, forced cleanup | Separate explicit approval; generic “fix it” is insufficient |

Re-check ownership, project, database target, ports and relevant active agents **immediately before every mutation** because preflight can become stale. This check **does not eliminate time-of-check/time-of-use races**: verify that installed ODS actually enforces atomic ownership validation, locking or equivalent documented concurrency protection throughout the mutation. If this cannot be verified, do not execute operations that might affect another worktree or agent. Never bypass locks; abort and reassess if state changes.

**Authorization boundary:** Never interrupt another checkout's active managed application, change shared database schema, adopt a legacy dataset, delete persistent data, or prune other agents' stacks without explicit authorization for that impact. If ownership or database target cannot be identified confidently, stop before mutation and report the blocker. Do not bypass locks, collision checks or process identity guards.

## 5. Choose the least disruptive mode

- **Frontend-only on supported macOS/Linux:** prefer `"$ODS" web dev` against an already healthy managed API. It is a foreground preview; check its reported URL. Its attachment and Ctrl-C semantics must be verified for the installed ODS. It does not provide backend migrations or workers. OAuth origin-sensitive tests may require a full stack.
- **Shared `minimal`:** UI/API work where workers are unnecessary.
- **Shared `default`:** ordinary backend/indexing and background-worker work.
- **Shared `full`:** integration work requiring the complete launch compound.
- **`--isolated`:** independent datasets, simultaneous backend branches, incompatible schemas, destructive fixtures or concurrency testing. Repeat `--isolated` for subsequent lifecycle commands when supported.
- **`--local-model-server`:** only for work that requires the local model server; confirm support and repeat necessary flags on start/restart.

Record resource budget: available host RAM, Docker memory allocation, free disk, existing container consumption, expected incremental requirements from project documentation or observed usage, and ODS-managed port availability. Compare demand with available capacity; if requirements are unknown, label uncertainty and avoid speculative multi-stack startup. Never invent universal thresholds.

An isolated stack may consume substantial memory even with application services stopped. Budget against available RAM, Docker allocation, current stacks and port availability. Never stop another agent's stack simply to reclaim resources. Choose a lighter profile or report resource constraints instead.

Windows foreground launchers may work differently from macOS/Linux managed stacks; verify platform support from the installed CLI. Do not emulate unsupported behavior using manual Docker lifecycle commands.

## 6. Start and discover

After preflight, and only if ownership/migration impact is authorized:

```bash
"$ODS" stack up --help
"$ODS" stack up --timeout 12m
"$ODS" stack status --json
```

The timeout and flags are **examples requiring local help verification**. `up` may prepare local env/dependencies, reuse shared infrastructure, apply pending migrations, and reconcile services. In shared mode, starting from a different worktree may stop the previous checkout's managed app and transfer ownership. Pending migrations may stop managed services and change the shared database schema. Never invoke `up` casually to inspect status.

Use the **reported** frontend URL and readiness endpoint, not a presumed `localhost:3000`. Observe the foreground/background command's exit code and status before claiming success. Keep secrets private; ask for a model key only when the requested test requires one.

## 7. Migration and persistent-data safety

Treat migrations, restores, drops, volume removal, and dataset replacement as data-impacting. Isolation alone does **not** establish disposable data or zero shared-infrastructure impact: identify and approve exact project, database, volumes, external dependencies and resource demands before startup. Before migration-capable startup, confirm exact project/database, shared versus isolated scope, pending migration state using supported diagnostics, potential service interruption, and data preservation requirements. Prefer ODS pending-aware migration handling. Do not run manual `db upgrade`/`db downgrade` while managed app services are running. Never reset a developer database for tests, silently switch databases, or bypass project locks. After a failed migration, **assume partial application is possible** until verified; inspect migration state and transaction behavior before resuming services. Never automatically downgrade, restore, reset or recreate a database. If partial-application semantics are unknown, preserve state and escalate; restoration/destructive recovery requires explicit approval. Require explicit approval for destructive restores/drops/volume deletion and for shared schema changes that could affect another worktree.

Legacy datasets require deliberate project selection, not timestamp guessing. Check ownership and any required legacy shutdown/adoption steps against current ODS docs before action. Keep `.vscode/.env` and `.vscode/.env.web` untracked and never print them.

## 8. Multiple agents, ports and ownership

Agents in one worktree can reuse its healthy stack. Shared infrastructure generally supports one active application checkout; `up` may hand off ownership, while other lifecycle commands should target the owning checkout. Isolated stacks have independent project/data/ports as supported by the installed ODS. Project-name collisions are not a reason to override ownership checks. Inspect status after every stop/start because application ports may be released and reassigned; do not hardcode web/API/MCP/model/metrics ports. Never kill unrelated processes to free a port.

## 9. Inspection and root-cause recovery

```bash
"$ODS" stack status --json
"$ODS" stack logs
"$ODS" stack logs --help
"$ODS" stack ls --all
```

Classify the failure **before retrying**:
1. Missing prerequisites/incompatible versions.
2. Docker daemon unavailable.
3. Image pull, build or registry error.
4. Dependency installation failure.
5. Port lease/collision.
6. Project identity/ownership conflict.
7. Migration/database connection failure.
8. Service startup crash.
9. Worker/indexing initialization failure.
10. Readiness timeout or frontend/API connectivity.
11. Memory, disk or CPU exhaustion.

For **every** recovery attempt: (1) capture timestamp, exit code and earliest causal error; (2) identify service and dependencies; (3) assess persistent-data changes; (4) select the smallest ODS-supported correction for that failure class; (5) recheck authorization and ownership; (6) execute once; (7) independently verify; (8) stop and escalate if the same failure persists. For example, diagnose port leases rather than restarting for a collision; do not retry a failed migration until the database state is understood; fix daemon availability before any stack retry. No speculative retry loops.

Record exact exit code, phase, affected service, relevant logs and earliest causal error. Preserve healthy services and data. Use ODS-supported recovery only after a plausible correction; do not repeatedly restart without new evidence. Process existence is not readiness. Verify documented health endpoints and the actual reported frontend URL.

## 10. Platform-specific diagnostics and setup traps

Do not treat Linux `/proc/<pid>/environ` as a macOS or Windows command. On Linux, inspect only the required variable when permitted, with output redaction. On macOS, use supported process/launch-environment inspection; on Windows use PowerShell-compatible diagnostics. Never dump full environments or secrets.

ODS may set `WEB_DOMAIN` to an HTTP web URL. A separate HTTPS proxy does not necessarily update the managed app's origin. For HTTPS cookies/OAuth, first inspect the **actual managed launch environment** using OS-appropriate safe methods and verify the installed ODS's documented test path. Do not stop or manually relaunch shared services without the ownership authorization preflight.

A relative `PYTHONPATH` may resolve incorrectly for workers launched from `backend/`. If indexing fails with a Python import error, verify working directories and resolved paths before changing anything. An example for a confirmed relative-path issue is:

```bash
PYTHONPATH="$PWD/backend" "$ODS" stack restart
```

Run only after verifying that the current directory is the repository root, the variable is the cause, and restarting is authorized.

## 11. Validation strategy by change type

| Change | Minimum relevant validation |
|---|---|
| CLI flags/commands | Unit and CLI behavior tests |
| Ownership/locking | Concurrent lifecycle and handoff tests in disposable worktrees |
| Port allocation | Collision, release and reassignment tests |
| Compose configuration | Compose config validation and relevant service startup |
| Database lifecycle | Disposable database and migration tests |
| Worker configuration | Real worker startup and bounded task |
| Frontend-only | Preview, frontend tests and browser smoke |
| Full-stack integration | Isolated stack, API readiness, browser smoke and required workers |

Read the repository's current ODS integration guide and test help before choosing commands. Use disposable worktrees and isolated data for tests creating accounts, changing providers, changing schemas or stopping services. Use Testcontainers Go when useful for isolated Go integration tests, **not** as a replacement for ODS full-stack tests. Never run destructive fixtures against shared developer data. Report `Passed`, `Failed`, `Not run`, or `Partially verified` with command and evidence; do not claim unexecuted tests passed.

## 12. Stop, down and prune

After preflight and ownership authorization, use supported commands:

```bash
"$ODS" stack stop
"$ODS" stack down
"$ODS" stack ls --all
```

`stop` is intended to stop managed application services while preserving infrastructure; `down` additionally stops infrastructure. Confirm exact installed-version effects, including port release and volume preservation, from help/docs. Do not treat either as permission to delete data. Inspect status afterward and ensure unrelated worktrees remain healthy.

Clean up only isolated stacks **started by this task**, normally with the matching isolated `stack down` command, unless the user requested otherwise. Do not shut down shared infrastructure just because a task ends. `prune`, `--idle`, `--force`, `--yes` and `--volumes` may affect other worktrees or persistent data; require explicit authorization and inspect targets first. Never infer that an orphaned volume is disposable.

## 13. Completion checklist and report

### Layered readiness evidence

Evaluate separately, when applicable: **process running**, **container health**, **application readiness endpoint**, **API connectivity**, **frontend accessibility**, **database connectivity**, **worker readiness**, and **functional smoke test**. Record each as Passed/Failed/Not run with exact endpoint or diagnostic, timestamp, exit code/HTTP result and redacted evidence. A working frontend alone does not prove a healthy full stack. Inspect required environment-variable **presence and configuration validity without printing values**.

Before claiming completion:
- Verify selected ODS command/version and documentation basis.
- Confirm correct worktree, project, profile, shared/isolated mode and ownership.
- Confirm no unintended handoff, migrations, database/volume changes or env-file exposure.
- Confirm frontend URL and documented readiness endpoint actually respond.
- Confirm required workers and bounded test tasks where relevant.
- Inspect status/logs and relevant test results.
- Confirm cleanup affected only task-owned isolated resources.

Report: **operation, project/worktree, selected ODS/version, OS, profile/mode, ownership/migration risks and approvals, reported URLs/ports, readiness evidence, tests, unresolved failures/integrations, resources left running, cleanup and verification limitations.** Do not claim success if startup, readiness or required workers remain unverified.

## 14. Acceptance tests for this skill

Distinguish evidence levels: **Document reviewed**, **CLI behavior verified**, **Local functional tests passed**, **Disposable integration tests passed**, **Cross-platform tests passed (list OS/shell versions)**, and **Production deployment independently validated**. These are distinct claims; none implies the next. Never claim general production safety from a disposable checkout.

For every acceptance scenario, record **preconditions, isolated test environment, exact procedure, expected measurable result, actual result, command/exit-code/log evidence, cleanup verification, and Pass/Fail/Not run**. A source-code review alone is not a passing runtime test. Include regression cases for previously fixed safety defects: rejected ownership transfers stay rejected; port collisions never terminate unrelated processes; failed startups preserve persistent volumes; failed migrations do not silently switch target databases. Execute only against disposable test resources and record before/after state. Sample measurable assertions: ownership remains unchanged on a blocked handoff; a permitted handoff updates reported owner; isolated ports/projects differ; pending migration changes only the designated disposable database; health endpoint returns the documented success response; cleanup removes only task-owned containers while unrelated stack status remains unchanged.

Run against a **real disposable Onyx checkout** to establish disposable integration-test evidence. Record evidence for: (1) healthy shared startup without unexpected handoff; (2) blocked or explicitly authorized cross-worktree handoff; (3) migration-aware preflight with a disposable DB; (4) frontend preview attachment and cleanup; (5) isolated concurrent stacks and port leasing; (6) controlled startup failure classification; (7) readiness and worker checks; (8) stop/down/prune data safety; (9) macOS/Linux/Windows behavior only on actually tested platforms. Mark each `Not run` until executed. Never manufacture results or run destructive tests on developer data.

**Release state:** Candidate specification, pending verification of ODS atomic concurrency behavior and disposable integration tests. Freeze generic safety wording after this revision; update it based on observed defects and verified implementation evidence.