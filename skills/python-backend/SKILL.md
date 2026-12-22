Description
Use when building, debugging, testing, optimizing, or securing Python backend applications, FastAPI, Flask, REST APIs, asynchronous services, database integrations, background workers, and production backend infrastructure.

Instructions
# Reference Pack — python-backend-engineering

Create a `references/` directory alongside `SKILL.md`.

## 1. fastapi-patterns.md

Cover:
- Application factory and lifespan management.
- Pydantic v2 request/response schemas.
- `pydantic-settings`.
- Dependency injection.
- SQLAlchemy 2.x sync and async session lifecycle.
- Service and repository boundaries.
- Centralized exception handling.
- HTTPX integration.
- Authentication dependencies.
- Pagination and database constraints.

Require concrete code examples for:
- Application initialization.
- Database session dependency.
- Service-layer transaction.
- Authenticated endpoint.
- HTTPX client lifecycle.
- Integration tests using pytest and HTTPX.

Important production rule:
Use Alembic migrations for production schema management. `Base.metadata.create_all()` may be acceptable for isolated tests, demos, or disposable development databases, but must not replace controlled production migrations.

## 2. database-transactions-migrations.md

Cover:
- SQLAlchemy 2.x.
- Session and connection lifecycle.
- Explicit transaction boundaries.
- Isolation levels.
- Optimistic and pessimistic locking.
- Unique and check constraints.
- Atomic updates.
- Deadlock prevention.
- N+1 queries.
- Connection pooling.
- Alembic migration workflows.

Require examples for:
- Atomic service operation.
- Concurrent duplicate prevention using database constraints.
- Optimistic locking.
- Safe pagination.
- Expand-and-contract migrations.
- Migration rollback or forward recovery.

Acceptance:
- No critical operation relies only on application-level duplicate checks.
- Every transaction has an explicit owner and boundary.
- Migration risks are assessed before destructive schema changes.
- Database constraints enforce critical invariants.

## 3. async-resilience.md

Cover:
- AsyncIO execution.
- Async HTTP and database clients.
- Blocking I/O avoidance.
- Bounded concurrency.
- Timeouts.
- Cancellation.
- Backpressure.
- Retry classification.
- Exponential backoff and jitter.
- Circuit breakers.
- Bulkheads.
- Connection management.

Require examples for:
- Async HTTP client lifecycle.
- Bounded concurrent tasks.
- Timeout handling.
- Safe retry policy.
- Cancellation propagation.

Acceptance:
- Every external network operation has a defined timeout.
- Retries are bounded.
- Non-idempotent operations are not blindly retried.
- Concurrency is bounded for resource-intensive operations.
- Blocking operations do not unintentionally block the event loop.

## 4. background-jobs.md

Cover:
- In-process versus durable jobs.
- Worker architecture.
- Queue selection.
- Retry and dead-letter handling.
- Job status persistence.
- Idempotent task execution.
- Graceful shutdown.
- Scheduling.
- Crash recovery.
- Transactional outbox patterns where appropriate.

Require examples for:
- Durable job submission.
- Job state transitions.
- Retry policy.
- Worker failure recovery.
- Duplicate task protection.

Acceptance:
- Critical jobs survive process restarts.
- Job states are observable.
- Retries do not duplicate irreversible side effects.
- Failed jobs have a defined recovery path.

## 5. security-verification.md

Cover:
- Threat modeling.
- Authentication and authorization.
- Object-level access control.
- Tenant isolation.
- Input validation.
- SQL injection.
- SSRF.
- Path traversal.
- Unsafe deserialization.
- Secret management.
- File upload security.
- Dependency security.
- Rate limiting.
- Security regression testing.

Python-specific tooling:
- Bandit.
- Semgrep.
- pip-audit.
- OSV-Scanner.
- Gitleaks.
- CodeQL where available.

Require:
- Threat model for sensitive features.
- Tests for unauthorized and cross-tenant access.
- Validation of external inputs.
- Dependency vulnerability assessment.
- Secret scanning where appropriate.
- Reproduction and validation of security findings.

Acceptance:
- Every sensitive operation has server-side authorization.
- No secrets are committed or exposed in logs.
- High-impact security findings are resolved or explicitly documented.
- Security tests cover identified threats, not merely happy paths.

## 6. financial-broker-systems.md

Cover:
- Decimal and integer tick/minor-unit representations.
- Currency and precision rules.
- Rounding policies.
- Order lifecycle state machines.
- Idempotency.
- Durable order intent.
- Transactional outbox patterns.
- Broker API ambiguity.
- Reconciliation.
- Market-data quality.
- Audit trails.
- Risk controls.

Financial precision:
Use Decimal or integer representations at financial boundaries. Preserve floating-point for appropriate ML, statistical and signal-processing calculations. Define explicit conversion and rounding boundaries.

Order lifecycle:
Define explicit states, for example:
CREATED → VALIDATED → PENDING_SUBMISSION → SUBMISSION_UNKNOWN → ACKNOWLEDGED → PARTIALLY_FILLED → FILLED

Also define rejection, cancellation, expiry, and recovery transitions.

Do not assume every broker follows the same state model. Map the broker's documented states into the internal model.

Idempotency:
- Persist a unique internal operation identifier.
- Enforce uniqueness at the database level.
- Associate broker identifiers when available.
- Persist submission attempts.
- Make retry decisions based on durable state.
- Prevent a repeated client request from creating another order.

Unknown outcomes:
When a broker request times out after submission:
1. Mark the outcome as unknown.
2. Do not immediately submit another order.
3. Query the broker using available client or broker identifiers.
4. Reconcile order and execution state.
5. Retry only when evidence establishes that resubmission is safe.

Outbox:
Use a transactional outbox where appropriate to atomically persist internal order intent and the event requiring external processing. Use an idempotent dispatcher and reconciliation process. Do not claim that a database transaction can atomically commit a remote broker operation.

Acceptance:
- Duplicate order requests cannot silently create duplicate internal operations.
- Ambiguous broker outcomes enter an explicit recovery state.
- Internal and broker order states can be reconciled.
- Critical state transitions are auditable.
- Monetary calculations use defined precision and rounding rules.
- Risk controls are enforced server-side.

## 7. testing-verification.md

Cover:
- pytest.
- pytest-asyncio.
- HTTPX.
- Test database isolation.
- Fixtures and factories.
- Unit and integration testing.
- API contract testing.
- Property-based testing with Hypothesis.
- Concurrency testing.
- Failure injection.
- Regression testing.
- Coverage interpretation.

Require tests for:
- Success and failure paths.
- Invalid inputs.
- Unauthorized access.
- Duplicate requests.
- Transaction rollback.
- Concurrent updates.
- Timeout and retry behavior.
- Worker recovery.
- API compatibility.

Acceptance:
- Every new critical behavior has a relevant test.
- Tests run against realistic dependencies where needed.
- Critical failure paths are tested.
- No test result is invented.
- Coverage percentage is not treated as proof of correctness.

## 8. packaging-observability.md

Cover:
- pyproject.toml.
- uv and lockfiles.
- Reproducible environments.
- Dependency groups.
- Ruff.
- mypy or Pyright.
- Docker.
- Configuration validation.
- Structured logging.
- Metrics.
- OpenTelemetry.
- Health and readiness checks.
- Graceful shutdown.
- Backups and recovery.
- Deployment rollback.

Acceptance:
- Dependency versions and environment setup are reproducible.
- Required configuration is validated.
- Sensitive data is excluded from logs.
- Critical failures are observable.
- Deployment and recovery procedures are documented.

## 9. acceptance-criteria.md

Use measurable, task-specific criteria.

For every task:
1. Define the behavior that must work.
2. Identify failure scenarios.
3. Identify data-integrity invariants.
4. Identify security boundaries.
5. Select measurable verification methods.
6. Define acceptable outcomes.
7. Record unresolved risks.

Do not invent universal numerical thresholds. Derive thresholds from project SLOs, workload requirements, threat models, and business constraints.

Use these statuses:
- PASS: Verified with evidence.
- FAIL: Verification identified a defect.
- BLOCKED: Verification could not be performed.
- NOT APPLICABLE: Not relevant, with a reason.

A production readiness verdict requires all critical applicable criteria to pass, with no unresolved critical blockers.