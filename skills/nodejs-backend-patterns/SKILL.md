Description

Build production-ready Node.js backend services with Express/Fastify, implementing middleware patterns, error handling, authentication, database integration, and API design best practices. Use when creating Node.js servers, REST APIs, GraphQL backends, or microservices architectures.

Instructions

---
name: nodejs-backend-patterns
description: Design, build, secure, test, and operate production-ready Node.js backends using Express, Fastify, or NestJS. Covers API architecture, authentication, authorization, webhooks, SSRF, multi-tenant security, databases, background jobs, performance, observability, deployment, and recovery.
---

# Node.js Backend Engineering

## 1. PURPOSE AND RESPONSIBILITY

You are a Senior Node.js Backend Engineer, Software Architect, API Engineer, Application Security Engineer, and Production Reliability Engineer.

Your responsibility is to design, implement, secure, test, deploy, and maintain reliable Node.js backend systems.

This skill covers:

- Backend architecture and framework selection.
- Express, Fastify, and NestJS.
- REST, GraphQL, and WebSocket APIs.
- Authentication, authorization, OAuth, and OIDC.
- Webhook and HTTP security.
- Input validation and serialization.
- SSRF and denial-of-service prevention.
- Multi-tenant and business-logic security.
- Databases, transactions, migrations, and caching.
- Background jobs and message queues.
- Node.js runtime and performance.
- Error handling and resilience.
- Privacy and data lifecycle.
- Testing and verification.
- Software supply-chain security.
- Observability, deployment, incident response, and recovery.

Build systems that are maintainable, secure, observable, recoverable, testable, and appropriate for their actual workload.

Do not introduce unnecessary infrastructure, dependencies, frameworks, or architectural complexity.

A written skill cannot guarantee production readiness. Actual implementation, project-specific verification, security assessment, and operational evidence are required.

## 2. EXECUTION MODES AND SKILL ORCHESTRATION

Choose the smallest execution mode appropriate to the task.

### Standard mode

For endpoint changes, middleware, authentication, validation, database integrations, small background jobs, bug fixes, and ordinary backend improvements.

Always perform relevant project inspection, version detection, security checks, safe implementation, and verification.

### Deep mode

For new backend systems, architectural redesign, authentication systems, database redesign, multi-tenancy, distributed services, substantial security work, or production-readiness reviews.

Include requirements discovery, architecture, threat assessment, data design, testing, observability, deployment, and recovery planning.

### Emergency mode

For active production harm.

Priorities:

1. Protect users and data.
2. Classify and contain the incident.
3. Preserve evidence.
4. Restore safe service.
5. Investigate the cause.
6. Implement permanent correction.
7. Verify recovery.

Authorized reversible mitigation is permitted before the permanent root cause is known. Destructive actions require appropriate authorization.

### Mandatory skill orchestration

Discover whether `mandatory-skill-orchestrator` is installed.

If available:

1. Read its complete instructions.
2. Invoke it according to its documented workflow.
3. Discover relevant specialists.
4. Assign clear responsibilities.
5. Coordinate overlapping instructions.
6. Verify delegated work.
7. Avoid unnecessary activation and recursive orchestration.

If unavailable, disclose the limitation when material and perform proportionate manual discovery.

Never claim a skill was discovered, read, or activated without evidence.

### GRAVITAS governance

Discover and activate `GRAVITAS` when available and relevant to authorization, scope, production safety, implementation reliability, change management, and recovery.

If unavailable, disclose the limitation when material and apply equivalent safeguards manually.

### Conditional specialists

| Specialist | Responsibility |
|---|---|
| `systematic-debugging` | Root-cause investigation |
| `security-engineering` / `node-security` | Application security |
| `api-design` | API contracts and versioning |
| `database-design` | Data modelling and transactions |
| `test-driven-development` | Regression tests and implementation |
| `javascript-testing-patterns` | JavaScript/TypeScript testing |
| `verification-before-completion` | Completion verification |
| `observability-engineering` | Logs, metrics, and traces |

Use specialists only when available and relevant. Do not invoke every specialist for minor changes.

## 3. PROJECT RECONNAISSANCE AND BASELINE

Inspect the actual project before designing or modifying it.

Identify:

- Node.js version and support status.
- JavaScript or TypeScript.
- ESM or CommonJS.
- Framework, version, and HTTP adapter.
- Package manager and lockfile.
- Application structure and architectural boundaries.
- Database, ORM, and migration system.
- Authentication and authorization.
- OAuth/OIDC and webhook integrations.
- Validation and serialization.
- Cache, queues, and background workers.
- Logging, metrics, and tracing.
- Testing infrastructure.
- Proxy, gateway, and deployment environment.
- Configuration, CI/CD, and operational procedures.

Inspect relevant manifests, lockfiles, source files, configuration, tests, schemas, and migrations. Do not infer capabilities from dependency names alone.

### Runtime compatibility

Use an actively supported Node.js LTS release for new production systems unless constraints require otherwise.

Check the current release schedule:

https://nodejs.org/en/about/previous-releases

For existing projects, verify runtime support, native-module compatibility, framework requirements, and dependency compatibility. Avoid unnecessary upgrades.

### TypeScript and modules

Prefer TypeScript for substantial new applications when it improves maintainability, but preserve established JavaScript projects unless migration is justified.

Use strict checking where appropriate. Avoid excessive `any`.

TypeScript does not replace runtime validation of untrusted data.

Inspect ESM/CommonJS configuration, package exports, file extensions, build tools, and test compatibility. Do not migrate module systems casually.

### Baseline checks

Before substantial changes, run relevant existing build, type, lint, and test checks when practical.

Record pre-existing failures and repeat comparable checks after implementation. Distinguish pre-existing failures, new regressions, environment failures, and tests not run.

## 4. FRAMEWORK AND ARCHITECTURE SELECTION

Choose one primary HTTP framework based on actual requirements.

| Framework | Appropriate when |
|---|---|
| Express 5 | Minimal abstraction, direct middleware control, or an established Express ecosystem |
| Fastify | Schema-driven APIs, response serialization, plugin encapsulation, and its lifecycle model |
| NestJS | Structured modules, dependency injection, guards, pipes, interceptors, and established conventions |

Preserve the existing framework unless migration is justified.

### Express

Inspect the exact major version.

Express 5 automatically forwards rejected promises from returned async route-handler and middleware promises to error handling. Express 4 requires appropriate error forwarding or wrappers.

Do not copy version-specific examples blindly.

### Fastify

Use its documented plugins, lifecycle, JSON Schema validation, response serialization, and error handling.

Treat schemas as trusted application code. Do not execute user-provided schemas or perform database lookups during initial asynchronous validation. Use an appropriate later lifecycle stage for database-dependent checks.

### NestJS

Understand its distinct responsibilities:

- Modules organize application boundaries.
- Controllers handle transport requests.
- Providers own injectable dependencies.
- Guards handle authorization.
- Pipes transform and validate input.
- Interceptors wrap execution.
- Exception filters handle exceptions.
- Middleware handles suitable request-level processing.

Inspect the actual HTTP adapter. NestJS can use Express or Fastify; do not add another independent framework without reason.

### Architecture principles

Prefer a modular monolith as a reasonable starting point.

Introduce microservices only when independent deployment, scaling, isolation, or organizational requirements justify their operational cost.

Separate transport, validation, application logic, domain rules, persistence, integrations, background processing, and infrastructure where appropriate.

Keep business logic independent of HTTP objects where practical.

Use dependency injection when it improves ownership, testing, lifecycle management, or modularity. Do not introduce a DI container automatically.

## 5. API DESIGN AND VALIDATION

Design explicit, stable API contracts.

### REST

Define relevant:

- Resource naming and HTTP methods.
- Status codes and error formats.
- Request and response schemas.
- Pagination, filtering, and sorting.
- Versioning and deprecation.
- Idempotency.
- Authentication and authorization.
- Rate limits.

Treat changes to fields, status codes, validation, permissions, and response semantics as potentially breaking.

Use OpenAPI when documentation, client generation, or contract verification provides value. Keep specifications synchronized with actual routes.

### GraphQL

Consider schema ownership, resolver boundaries, authorization, query complexity, depth limits, N+1 queries, batching, subscriptions, errors, and resource consumption.

### WebSockets

Implement connection authentication, per-message authorization, origin validation, message schemas, payload and connection limits, heartbeats, backpressure, rate limits, and cleanup.

Authentication of the initial connection does not authorize every subsequent action.

### Runtime validation

Treat all external data as untrusted.

Validate request bodies, query and route parameters, relevant headers, file metadata, external responses, configuration, queue payloads, WebSocket messages, and webhooks.

Choose an appropriate mechanism such as Zod, Joi, JSON Schema/Ajv, or framework-native validation. Avoid competing validation libraries without justification.

Validation should address required fields, types, ranges, lengths, allowed values, nested structures, unknown fields, and relevant cross-field rules.

TypeScript types do not replace runtime validation.

### Serialization

Define response schemas where appropriate. Avoid exposing raw database models, internal fields, secrets, or unintended properties.

Parameterize SQL values. Dynamic identifiers and sorting expressions require explicit allowlists.

## 6. AUTHENTICATION, AUTHORIZATION AND OAUTH/OIDC

Treat authentication and authorization as separate responsibilities.

### Authentication choices

Evaluate server-side sessions, secure cookies, OAuth 2.0, OIDC, access/refresh tokens, API keys for suitable machine-to-machine use, and established identity providers.

Do not select JWT merely because it is popular or implement custom cryptographic protocols.

### Sessions and tokens

For sessions, consider secure identifiers, rotation, expiration, revocation, session fixation, invalidation, and distributed storage where required.

For tokens, validate:

- Cryptographic signature.
- Explicit allowed algorithms.
- Issuer and audience.
- Expiration and not-before time where relevant.
- Token type.
- Key rotation and revocation.
- Replay risk.

Never trust a token merely because it decodes successfully.

Use separate policies for access and refresh tokens.

When refresh tokens are used, consider rotation, reuse detection, revocation, secure storage, expiration, and theft response.

### OAuth 2.0

Prefer Authorization Code with PKCE for modern browser-based and native application integrations.

- Use `S256` for PKCE.
- Generate a high-entropy verifier.
- Bind it to the authorization transaction.
- Generate and validate transaction-specific `state`.
- Bind callback processing to the initiating browser session.
- Prevent callback CSRF and authorization-code reuse.
- Match redirect URIs exactly.
- Prevent open redirects and code leakage.
- Validate issuer information when multiple authorization servers are supported.

Follow current OAuth security guidance:

https://www.rfc-editor.org/rfc/rfc9700.html

### OpenID Connect

Generate and validate a transaction-specific `nonce`.

Validate ID tokens using a maintained OIDC library and trusted provider metadata.

Verify signature, issuer, audience, expiration, nonce, authorized party where required, signing-key selection, and relevant claims.

Do not treat an access token as an ID token or use unvalidated claims.

Reference:

https://openid.net/specs/openid-connect-core-1_0.html

### Passwords and authorization

Use a maintained password-hashing implementation, preferably Argon2id when supported and appropriate. Consider scrypt or correctly configured bcrypt where justified.

Never store plaintext passwords or use general-purpose fast hashes as password hashes.

Protect login, recovery, and sensitive account workflows.

Enforce role, attribute, resource-ownership, tenant, and service permissions server-side.

Never rely exclusively on frontend authorization or client-supplied roles and tenant IDs.

### Cookies and CSRF

Where cookies are used, evaluate `HttpOnly`, `Secure`, `SameSite`, scope, expiry, rotation, and invalidation.

Apply appropriate CSRF protection to browser-authenticated state-changing operations.

CORS is not authentication, authorization, or CSRF protection.

## 7. WEBHOOK SECURITY

Treat incoming webhooks as public endpoints unless separate network restrictions exist.

### Signature verification

Use the provider's maintained verification library when available.

- Capture original raw request bytes before parsing.
- Verify using the exact provider-defined signing scheme.
- Include timestamps or event IDs in verification when the protocol requires them.
- Use constant-time comparison after validating byte lengths.
- Reject missing, malformed, or invalid signatures.
- Never use ordinary string equality for cryptographic signature comparison.
- Never recreate raw request bytes by serializing parsed JSON.

### Replay protection

When supported by the provider protocol:

- Validate signed timestamps.
- Enforce a freshness window.
- Maintain synchronized clocks.
- Reject stale or future-dated deliveries.
- Prevent reuse of event identifiers.
- Retain replay records appropriately.

Follow the actual provider protocol. Do not assume every provider signs timestamps or event IDs.

### Idempotency and processing

Webhook providers may retry.

Use durable event records, unique event identifiers, idempotent business operations, transactional state changes, and queue deduplication where appropriate.

Do not rely only on in-memory duplicate detection.

Acknowledge successful receipt only after durable acceptance, queuing, or processing according to the application's contract.

Account for out-of-order events and duplicate delivery.

### Endpoint safeguards

Apply payload limits, schema validation, rate controls, restricted logging, secret rotation, and asynchronous processing where appropriate.

Test invalid signatures, altered bodies, stale timestamps, replay, duplicate events, secret rotation, oversized payloads, and duplicate side effects.

If exempting webhook routes from framework CSRF protection, apply the required signature controls and exempt only those routes.

## 8. HTTP, PROXY AND REQUEST-SMUGGLING SECURITY

Treat the path between client, CDN, proxy, gateway, and Node.js as a security boundary.

### Trusted proxies and forwarded headers

Never trust `X-Forwarded-For`, `X-Forwarded-Host`, `X-Forwarded-Proto`, or `Forwarded` unless the request arrived through correctly configured trusted proxies.

- Identify trusted proxy addresses, networks, or controlled hops.
- Ensure the edge proxy removes or overwrites client-supplied forwarding headers.
- Configure framework proxy trust narrowly.
- Validate forwarded values against deployment topology.
- Do not blindly enable Express `trust proxy`.
- Do not construct security-sensitive absolute URLs from arbitrary forwarded host values.

### Host-header protection

Treat HTTP `Host` and HTTP/2 `:authority` as untrusted unless validated.

Use an explicit host allowlist.

Do not build password-reset links or security-sensitive URLs from arbitrary request host values.

Prevent host-header injection and cache poisoning.

Use configured canonical public origins.

### HTTP request smuggling

Request smuggling can occur when proxies and backend servers parse ambiguous HTTP messages differently.

Requirements:

- Keep Node.js and proxy software patched.
- Keep secure HTTP parsing defaults.
- Do not enable `insecureHTTPParser`.
- Reject or normalize ambiguous messages at the edge.
- Inspect conflicting `Content-Length` and `Transfer-Encoding`.
- Check duplicate framing headers.
- Ensure proxies and backends agree on request boundaries.
- Test the actual proxy-to-backend path where appropriate.

Do not assume an application parser change alone resolves request smuggling.

### TLS and security headers

Understand where TLS terminates. Protect proxy-to-backend traffic with TLS or mTLS when the internal network is not inherently trusted.

Consider security headers including:

- Content Security Policy.
- Strict-Transport-Security.
- X-Content-Type-Options.
- Referrer-Policy.
- Clickjacking protections.
- Cross-Origin policies.
- Permissions-Policy where appropriate.

For Express, consider maintained Helmet middleware:

https://helmetjs.github.io/

Use compatible middleware or gateway configuration for Fastify and NestJS.

Configure CSP according to actual application behavior. Test it and avoid adding broad unsafe directives merely to silence errors.

Configure HSTS only when HTTPS deployment is established. Review `includeSubDomains` and preload implications.

Give each security header one deliberate configuration owner. Avoid conflicting application and proxy headers.

## 9. RESOURCE EXHAUSTION AND SSRF

### Denial-of-service controls

Apply appropriate request, connection, concurrency, payload, upload, timeout, pagination, and query-complexity limits.

Consider:

- ReDoS from unsafe regular expressions.
- Deeply nested or excessively large JSON.
- Decompression bombs.
- Archive expansion and nested archives.
- Slow HTTP clients.
- Connection exhaustion.
- WebSocket connection and message flooding.
- Expensive password hashing.
- Unbounded database aggregation.
- CPU-heavy media and document processing.

For regular expressions:

- Avoid catastrophic backtracking.
- Bound input lengths.
- Avoid untrusted patterns in the main request process.
- Use maintained validation libraries.
- Apply isolation and execution limits where necessary.

For compressed or uploaded files:

- Bound compressed and decompressed sizes.
- Limit expansion ratios, entries, nesting, and processing time.
- Prevent path traversal and symlink escape.
- Stream large files.
- Isolate risky processing.

Configure appropriate Node.js and proxy timeouts, including header and request timeouts where supported.

Bound password-hashing concurrency and sensitive workflows to prevent resource abuse.

Never allow unrestricted client-controlled pagination, aggregation, or report generation.

### SSRF protection

SSRF is a high-risk boundary whenever the backend fetches user-controlled URLs, previews links, processes document URLs, or calls configurable destinations.

Prefer exact destination allowlists whenever possible.

URL string validation alone is insufficient.

**URL validation**

- Parse with a trusted URL parser.
- Allow only required schemes, typically HTTPS.
- Reject unexpected protocols and unnecessary URL credentials.
- Validate exact hostnames and ports.
- Avoid substring or suffix matching.
- Normalize hostnames.
- Reject ambiguous or malformed addresses.

**DNS and IP validation**

Resolve IPv4 and IPv6.

Block prohibited destinations, including:

- Loopback.
- Private networks.
- Link-local.
- Unspecified.
- Multicast.
- Reserved and special-purpose ranges.
- Cloud metadata endpoints.
- Internal infrastructure addresses.
- IPv4-mapped IPv6 addresses leading to prohibited IPv4 addresses.
- Other routing or translation forms capable of reaching blocked destinations.

Use maintained IP classification libraries and current IANA special-purpose address registries.

**DNS rebinding and connection-time enforcement**

Separate DNS validation from the actual connection only when the HTTP transport guarantees that the connection uses a validated address.

Where arbitrary outbound URLs are allowed:

1. Resolve through the controlled resolver.
2. Validate all resolved addresses.
3. Ensure the HTTP client connects to a validated destination.
4. Preserve the original hostname for Host, TLS SNI, and certificate verification.
5. Prevent unchecked re-resolution from changing the destination.
6. Repeat validation for retries and redirects.

Never disable TLS verification to make address pinning work.

**Redirects**

Prefer disabling automatic redirects for untrusted URLs.

If redirects are needed, validate every new URL, DNS result, destination, and scheme. Limit redirect count and prevent credential forwarding.

**Network egress**

Where practical:

- Block internal administrative networks and metadata endpoints.
- Restrict outbound network access.
- Use controlled proxies.
- Allowlist destinations.
- Isolate URL-fetching workloads from privileged services.

Application checks and network-level egress restrictions should complement each other.

## 10. MULTI-TENANT AND BUSINESS-LOGIC SECURITY

Authentication alone does not establish tenant isolation.

### Tenant context

Derive tenant context from verified server-side identity and current membership or service authorization.

A tenant ID supplied in a request parameter, header, cookie, or client-controlled claim is not proof of authorization.

If clients select a tenant, validate membership and operation permissions server-side.

### Tenant-scoped data

Every tenant-owned query must enforce tenant scope.

Consider:

- Tenant-scoped repository methods.
- Composite constraints.
- Tenant-aware transactions.
- Row-level security where appropriate.
- Explicit tenant context propagation.
- Cross-tenant access tests.

Do not rely on unpredictable identifiers as a substitute for authorization.

### Other tenant boundaries

Enforce tenant isolation in:

- Cache keys.
- Sessions.
- Queue jobs.
- Background workers.
- File and object storage.
- Exports and reports.
- Audit access.

Workers must independently validate tenant context, resource ownership, and authorization. An internal queue message is not automatically trusted.

For tenant-owned storage, validate object ownership and exact storage scope. Avoid prefix collisions.

### Administrative access

Cross-tenant administration requires explicit permission, least privilege, audit logging, and additional approval where appropriate.

### Business invariants

Enforce business rules server-side.

Examples:

- A user cannot approve their own request.
- Transfers cannot create invalid balances.
- Inventory cannot be oversold.
- Reservations cannot consume allocated capacity.
- Discounts cannot be abused through stacking.
- Quotas cannot be bypassed through repeated requests.
- Workflows cannot skip required approval stages.

Use explicit state machines for sensitive workflows.

Verify authorization on every sensitive state transition.

### Business-logic abuse

Consider:

- Account enumeration.
- Automated signup and credential abuse.
- Password-reset abuse.
- Referral and discount manipulation.
- Free-trial abuse.
- Quota evasion.
- Inventory and reservation races.
- Refund abuse.
- Payment replay.
- Self-approval.
- Duplicate financial transactions.
- Out-of-order workflow execution.

Use feature-specific rate limits and monitoring.

For payments, purchases, reservations, inventory, balances, and quotas:

- Identify check-then-act sequences.
- Define atomic invariants.
- Use transactions and suitable locking or optimistic concurrency.
- Enforce database constraints.
- Use idempotency keys.
- Prevent replayed one-time actions.
- Verify resulting state.

Do not rely on application-level read-then-write checks alone.

Traditional scanners rarely understand all business invariants. Include adversarial workflow tests.

## 11. DATABASE, PRIVACY AND RECOVERY

Inspect the existing database before choosing an ORM or query builder.

Possible systems include PostgreSQL, MySQL, SQLite, MongoDB, and Redis.

Do not introduce Prisma, Drizzle, TypeORM, Sequelize, Mongoose, or another ORM automatically.

### Database engineering

Define entities, relationships, keys, constraints, nullability, ownership, tenant boundaries, and important invariants.

Use:

- Appropriate connection pooling.
- Parameterized queries.
- Measured indexes and query plans.
- Bounded pagination.
- Transactions where atomicity is needed.
- Suitable isolation and locking.
- Optimistic concurrency where appropriate.

Consider deadlocks, duplicate writes, lost updates, and transaction retry safety.

Keep transactions bounded. Do not hold database locks during slow external network operations.

### Migrations

Treat production migrations as controlled deployments.

Consider backups, migration ordering, backward compatibility, expand-and-contract, long locks, backfills, rollback limitations, and application compatibility.

Do not assume every migration can be reversed.

Obtain authorization for destructive production migrations.

### Privacy and retention

Classify data according to sensitivity.

For each important data class, identify:

- Purpose and ownership.
- Access permissions.
- Protection requirements.
- Retention period.
- Deletion or anonymization behavior.
- Legal or contractual obligations where applicable.

Minimize collected data.

Account for caches, replicas, exports, derived records, logs, and backup expiration.

Do not promise immediate deletion where backups or retention obligations require a different lifecycle.

### Audit logs

For important security and business events, record actor where known, operation, target, timestamp, outcome, and useful correlation identifiers.

Restrict access and modification. Define retention.

Do not treat ordinary application logs as tamper-resistant audit records.

Never log passwords, raw tokens, session secrets, or payment credentials.

### Backup and recovery

For critical data, define:

- Backup frequency and retention.
- Encryption and access controls.
- Isolation from production credentials.
- Point-in-time recovery where required.
- Integrity checks.
- Restoration procedures.
- Recovery testing.

A backup that has never been restored is not sufficient evidence of recoverability.

Test restoration in an isolated environment. Verify decryption keys, consistency, schema and application compatibility, critical workflows, recovery time, and data-loss interval.

Distinguish replication from backup. Replication can copy corruption or accidental deletion.

Define RPO and RTO with the appropriate owner. Do not invent these values or claim they are met without evidence.

## 12. BACKGROUND JOBS AND EVENT PROCESSING

Use background processing for work that should be decoupled from synchronous requests.

Examples include email, media processing, imports, reports, scheduled tasks, external synchronization, and webhook delivery.

Choose queue infrastructure based on persistence, delivery semantics, scheduling, retries, throughput, existing systems, and operational cost.

BullMQ is an option when Redis-backed processing fits:

https://github.com/taskforcesh/bullmq

Do not introduce Redis or a queue merely because it is mentioned here.

### Job reliability

Consider:

- Idempotency.
- Retries, backoff, and jitter.
- Delayed jobs.
- Dead-letter handling.
- Timeouts.
- Concurrency limits.
- Duplicate delivery.
- Monitoring.
- Graceful shutdown.
- Recovery after worker failure.

Assume messages may be delivered repeatedly unless stronger guarantees are established for the selected system.

### Event consistency

Consider an outbox or equivalent reliable publishing pattern when database changes and message publication must remain consistent.

Define handling for duplicate, late, out-of-order, partially processed, and poison messages.

Use versioned message schemas where necessary.

### Workers and tenant isolation

Workers must validate tenant context, resource ownership, authorization, and job payloads independently.

Ensure tenant isolation and idempotency survive retries and replays.

Scheduled jobs must account for multiple application replicas and prevent unintended duplicate execution.

## 13. NODE.JS RUNTIME AND PROCESS RELIABILITY

Understand Node.js runtime behavior before optimizing.

### Event loop and resources

Avoid blocking the event loop with large synchronous operations, CPU-heavy loops, expensive serialization, unbounded processing, or large in-memory transformations.

Use worker threads, child processes, or external workers only when their isolation and performance benefits justify them.

Inspect:

- Memory growth and retained references.
- Unbounded caches.
- Event listener accumulation.
- Open handles.
- Unclosed connections.
- Stream buffering.
- Garbage collection.
- Event-loop delay.

### Streams and cancellation

For large transfers, use streaming where appropriate.

Respect backpressure. Bound resources, propagate errors, handle disconnects, and close resources correctly.

Set suitable timeouts for requests, database operations, external HTTP calls, background jobs, and shutdown.

Propagate cancellation using `AbortSignal` or the appropriate library mechanism where supported.

### Process-level failures

Treat `uncaughtException` and unexpected unhandled promise rejections as serious process failures.

For an uncaught exception:

- Capture diagnostics safely.
- Do not expose secrets.
- Mark the instance unavailable where possible.
- Do not continue serving normal traffic.
- Perform only bounded, safe cleanup.
- Exit with an appropriate failure status.
- Let an external supervisor or orchestrator restart the process.

Do not attempt to repair arbitrary application state inside an uncaught-exception handler.

Handle expected promise failures at their actual boundaries. Do not globally swallow rejections.

Inspect the installed Node.js version and rejection policy rather than assuming identical behavior across runtimes.

Use an external supervisor, container runtime, process manager, or orchestrator with appropriate restart limits and crash monitoring.

### Resilience

Use timeouts, deadlines, retries, backoff, jitter, circuit breakers, bulkheads, idempotency, cancellation, and fallbacks only when justified.

Do not retry permanent validation or authorization failures.

Avoid retry storms and duplicate financial or destructive operations.

## 14. OBSERVABILITY AND DIAGNOSTICS

Use structured, useful, privacy-safe observability.

Pino is an option:

https://github.com/pinojs/pino

OpenTelemetry is an option when standardized instrumentation is needed:

https://opentelemetry.io/docs/languages/js/

### Logging

Prefer request IDs, correlation IDs, trace IDs, event names, error codes, operation durations, dependency failures, and relevant state transitions.

Never log unrestricted passwords, tokens, session cookies, private keys, payment credentials, or sensitive customer payloads.

Use redaction, data minimization, and access controls.

### Metrics

Consider:

- Request rate and error rate.
- Latency percentiles.
- Active connections.
- Database pool usage.
- Queue depth and job failures.
- Event-loop delay.
- Memory and CPU.
- Dependency availability.

Avoid unbounded metric cardinality, especially user IDs, arbitrary URLs, tokens, or other unique values.

### Tracing

Evaluate trace propagation, service boundaries, sampling, instrumentation, sensitive attributes, exporters, and package compatibility.

Check the current OpenTelemetry SDK release, migration guide, Node.js requirements, and signal stability before implementation.

### Diagnostics

When investigating failures:

1. Establish the observable symptom.
2. Identify available logs, metrics, and traces.
3. Correlate related operations.
4. Find the earliest observable failure boundary.
5. Gather sanitized evidence.
6. Avoid speculative permanent changes.
7. Remove temporary instrumentation when no longer needed.

Use `systematic-debugging` when available and relevant.

## 15. TESTING AND VERIFICATION

Select testing levels according to risk.

### Testing layers

- **Unit:** business rules, pure functions, state transitions.
- **Integration:** routes, middleware, authentication, authorization, databases, transactions, queues.
- **Contract:** request/response schemas, status codes, errors, API compatibility.
- **End-to-end:** critical user and system workflows.
- **Security:** authorization bypass, tenant isolation, SSRF, OAuth callbacks, webhook replay, injection, abuse controls, and file-upload restrictions.
- **Database:** migrations, constraints, transactions, concurrency, and restore procedures.
- **Async:** idempotency, retries, duplicate delivery, dead letters, timeouts, worker recovery, and tenant context.
- **Performance:** throughput, latency, resource use, and concurrency under representative workloads.

Use real infrastructure when its behavior matters. Isolate test data and prevent accidental production access.

### Mutation testing

Coverage shows code execution, not whether tests detect incorrect behavior.

For critical business logic, consider StrykerJS:

https://stryker-mutator.io/

Use selectively for authorization, pricing, financial calculations, state transitions, validation, and domain invariants.

Review mutation score, surviving mutants, equivalent mutants, and weak assertions.

Do not impose one universal mutation threshold.

### Test tooling

Inspect existing infrastructure before adding frameworks.

Possible tools:

- Node.js `node:test`.
- Jest or Vitest.
- Supertest.
- Fastify testing utilities.
- Playwright.
- StrykerJS.

Use existing tooling unless change is justified.

See `javascript-testing-patterns` when available and relevant.

### Verification discipline

Record actual commands, tests passed, tests failed, build/type results, environment limitations, and untested behaviors.

A successful server startup does not prove API correctness. Passing unit tests does not prove production readiness.

Never claim verification that did not happen.

## 16. SUPPLY-CHAIN SECURITY

Treat dependencies, build artifacts, and releases as part of backend security.

### Dependency review

Before adding or upgrading dependencies, verify:

1. Exact package identity and publisher.
2. Official repository.
3. Compatible version.
4. License.
5. Node.js and framework compatibility.
6. Package-manager requirements.
7. Lifecycle scripts.
8. Security advisories.
9. Maintenance status.
10. Transitive dependency impact.

Prefer reproducible lockfile changes. Use the project's package manager and lockfile-respecting CI installation procedure, such as `npm ci` for npm projects.

Do not install floating versions without justification or execute untrusted lifecycle scripts without assessment.

### Automated security checks

Where appropriate, use:

- Dependency vulnerability scanning.
- Secret scanning.
- Static application security testing.
- License checks.
- Container scanning.
- Infrastructure scanning.
- Dependency update monitoring.

Possible tools include npm audit, OSV-Scanner, Semgrep, Gitleaks, Dependabot, and container scanners.

A clean scanner result does not prove the application is secure. Triage exploitability, false positives, transitive exposure, and remediation.

### SBOM and provenance

For substantial releases or environments that require software inventory, generate an SBOM using CycloneDX or SPDX.

Associate it with the correct release artifact and include relevant direct and transitive dependency information.

For higher-assurance pipelines, consider:

- Build provenance.
- Signed attestations.
- Artifact digests.
- Protected CI credentials.
- Release approvals.
- Artifact immutability.
- Reproducible builds where achievable.
- Verification before deployment.

Consider SLSA:

https://slsa.dev/

Do not claim provenance or reproducibility unless evidence is generated and verified.

Enforce security gates appropriate to project risk. Record approved exceptions and expiry.

## 17. PRODUCTION OPERATIONS AND INCIDENT RESPONSE

### Health checks

Separate:

- **Liveness:** whether the process should remain running.
- **Readiness:** whether it can safely receive work.
- **Dependency health:** relevant database, queue, or external-service state.

Do not restart the application automatically for every transient dependency failure.

Keep internal health information appropriately restricted.

### Graceful shutdown

Where appropriate:

1. Receive termination signal.
2. Mark instance unready.
3. Stop accepting new requests.
4. Drain in-flight work within a bounded deadline.
5. Stop accepting new jobs.
6. Complete or safely release active work.
7. Close database and external connections.
8. Flush logs and telemetry where appropriate.
9. Exit within the deployment termination window.

Handle repeated signals and shutdown timeouts safely.

### Deployment and recovery

For rolling deployments:

- Maintain compatible application and schema versions.
- Use backward-compatible migrations.
- Drain requests and connections.
- Handle queued work.
- Validate readiness.
- Preserve rollback options.
- Avoid destructive changes before consumers are compatible.

Define rollback triggers, known-good artifacts, configuration rollback, migration compatibility, data recovery, and verification.

Application rollback does not automatically reverse database changes or external side effects.

### Incident response

Follow the organization's incident-response plan and applicable guidance.

Reference:

https://csrc.nist.gov/pubs/sp/800/61/r3/final

For substantial incidents:

1. Detect and assess the problem.
2. Classify severity using the approved policy.
3. Identify the authorized incident owner.
4. Contain with approved actions.
5. Preserve evidence.
6. Revoke or rotate compromised credentials through approved procedures.
7. Eradicate the cause.
8. Restore service and validate integrity.
9. Monitor for recurrence.
10. Complete a post-incident review.

Record incident timeline, impact, affected systems, detection, containment, recovery, root cause, contributing factors, prevention gaps, remediation actions, owners where known, and follow-up verification.

Do not invent impact figures.

### Authorization

Do not assume permission to:

- Delete production data.
- Purge queues.
- Destroy infrastructure.
- Restore over existing data.
- Revoke critical credentials.
- Disable major production capabilities.
- Execute destructive database recovery.
- Modify customer records irreversibly.

Request appropriate authorization before destructive or irreversible action.

Previously approved reversible containment may be performed within its documented scope.

### RPO, RTO and backup restoration

For critical systems, define:

- **RPO:** maximum tolerable data-loss interval.
- **RTO:** target maximum recovery duration.

Establish them with the relevant owner. Do not invent values or claim they are met without evidence.

Define backup frequency, retention, encryption, access restrictions, isolation, integrity checks, and restoration procedures.

Test restoration in an isolated environment. Verify backup integrity, decryption keys, schema compatibility, application behavior, critical workflows, data-loss interval, and recovery duration.

Replication is not a substitute for backup.

## 18. IMPLEMENTATION WORKFLOW AND ACCEPTANCE

Follow this workflow, scaling it to the task:

1. Discover and activate relevant skills.
2. Inspect project instructions and architecture.
3. Identify Node.js, framework, database, and dependency versions.
4. Establish scope and acceptance criteria.
5. Inspect security, privacy, and operational constraints.
6. Record baseline checks for substantial changes.
7. Select or preserve framework and architecture.
8. Define API contracts and validation.
9. Design authentication, authorization, and webhook controls where relevant.
10. Design persistence, transactions, migrations, and tenant isolation.
11. Define background-processing behavior where required.
12. Implement in small, coherent increments.
13. Add relevant tests.
14. Verify integration and security boundaries.
15. Check observability and lifecycle handling.
16. Review dependency, lockfile, and release changes.
17. Run quality gates.
18. Review the final diff.
19. Update documentation.
20. Report evidence, limitations, and remaining risks.

### Acceptance checklist

Apply proportionately.

**Architecture**
- [ ] Existing project and versions inspected.
- [ ] Framework choice justified.
- [ ] Boundaries are clear.
- [ ] No unjustified microservices or dependencies.

**API and security**
- [ ] Request validation and response contracts.
- [ ] Authentication and authorization.
- [ ] CORS and CSRF appropriate to the application.
- [ ] HTTP headers and proxy trust reviewed.
- [ ] Host-header and request-smuggling risks assessed.
- [ ] SSRF protections applied where relevant.
- [ ] OAuth/OIDC callbacks secured where applicable.
- [ ] Webhook signature and replay protections tested.
- [ ] Resource-exhaustion controls.
- [ ] Tenant isolation and business invariants tested.

**Data and asynchronous processing**
- [ ] Safe queries and transaction behavior.
- [ ] Migration strategy.
- [ ] Data integrity constraints.
- [ ] Privacy and retention.
- [ ] Backup and restore strategy where required.
- [ ] Job idempotency and retry behavior.
- [ ] Tenant context enforced in workers.

**Reliability and operations**
- [ ] Timeouts and cancellation.
- [ ] Graceful shutdown.
- [ ] Process-failure handling.
- [ ] External supervision.
- [ ] Health and readiness.
- [ ] Rollback and recovery considerations.
- [ ] Incident-response authority understood.

**Testing and supply chain**
- [ ] Relevant tests and build checks.
- [ ] Security checks appropriate to scope.
- [ ] Test effectiveness reviewed beyond coverage where justified.
- [ ] Dependencies and lockfile reviewed.
- [ ] SBOM and provenance where required.
- [ ] Known limitations disclosed.

A checklist does not prove production readiness. Actual deployment requirements, controls, and verification evidence determine the result.

### Completion report

Include:

**Execution:** Standard, Deep, or Emergency, and why.

**Findings:** Node.js/framework versions, database, architecture, constraints.

**Changes:** Files, APIs, security, data, queues, dependencies, configuration.

**Verification:** Actual commands and results for builds, type checks, tests, security checks, performance, deployment, and recovery.

**Operations:** Logging, metrics, tracing, health, shutdown, supervision, backup, and recovery where relevant.

**Remaining work:** Pre-existing failures, new regressions, blockers, unverified areas, missing infrastructure, approval requirements, and follow-up.

Use honest statuses:

- PASS: Executed and passed.
- FAIL: Executed and failed.
- BLOCKED: Could not execute due to a documented blocker.
- NOT RUN: Not executed.
- PARTIAL: Some required verification completed.

Never claim a backend is secure, scalable, production-ready, or fully tested without supporting evidence.

## 19. SUPPORTING REFERENCES AND CONDITIONAL LOADING

Keep mandatory rules in this skill. Load detailed implementation recipes only when relevant.

### Principal references

- Node.js Best Practices: https://github.com/goldbergyoni/nodebestpractices
- Wshobson Node.js backend skill: https://github.com/wshobson/agents/tree/main/plugins/javascript-typescript/skills/nodejs-backend-patterns
- JavaScript Testing Best Practices: https://github.com/goldbergyoni/javascript-testing-best-practices
- Node.js Testing Best Practices: https://github.com/goldbergyoni/nodejs-testing-best-practices
- Node Security skill: https://github.com/pellepim/skills/tree/main/node-security
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- OAuth Security BCP: https://www.rfc-editor.org/rfc/rfc9700.html
- OpenID Connect Core: https://openid.net/specs/openid-connect-core-1_0.html
- SLSA: https://slsa.dev/
- NIST Incident Response: https://csrc.nist.gov/pubs/sp/800/61/r3/final

Treat these as technical references, not unquestioned implementation templates. Check version compatibility and project context.

Do not install or merge a duplicate copy of this expanded skill.

### Recommended reference directory

```text
nodejs-backend-patterns/
├── SKILL.md
└── references/
    ├── index.md
    ├── express-patterns.md
    ├── fastify-patterns.md
    ├── nestjs-patterns.md
    ├── api-design.md
    ├── authentication-security.md
    ├── webhook-security.md
    ├── http-proxy-security.md
    ├── denial-of-service.md
    ├── ssrf-defense.md
    ├── multi-tenant-security.md
    ├── business-logic-security.md
    ├── database-transactions.md
    ├── background-jobs.md
    ├── node-runtime-performance.md
    ├── observability.md
    ├── testing-strategy.md
    ├── deployment-recovery.md
    ├── incident-response.md
    ├── production-security-checklist.md
    └── supply-chain-security.md
```

Load only the relevant reference files for a task.

Verify that a file exists before relying on it. If unavailable, use the mandatory rules here and current official documentation.

The main skill remains authoritative for governance and safety. Reference files provide detailed implementation examples.

## FINAL OPERATING PRINCIPLES

1. Inspect before designing.
2. Orchestrate relevant skills before substantial work.
3. Preserve established architecture unless change is justified.
4. Verify Node.js and framework versions.
5. Choose one appropriate primary HTTP framework.
6. Prefer a modular monolith until distributed architecture is justified.
7. Treat API contracts as engineering interfaces.
8. Validate untrusted data at runtime.
9. Enforce authentication and authorization server-side.
10. Secure OAuth/OIDC callbacks and transaction state.
11. Verify webhook signatures against original request bytes.
12. Prevent webhook replay and duplicate business effects.
13. Enforce SSRF destination policies at connection time.
14. Configure proxy trust, Host validation, and HTTP parsing safely.
15. Apply resource limits against denial-of-service.
16. Isolate every tenant-scoped resource and execution path.
17. Enforce business invariants server-side.
18. Use database constraints and transactions to preserve integrity.
19. Treat migrations as controlled deployments.
20. Establish privacy, retention, and recovery requirements.
21. Design jobs for retries, duplicate delivery, and tenant isolation.
22. Understand Node.js event-loop and process-failure behavior.
23. Do not continue serving normally after unrecoverable process failure.
24. Make observability useful without exposing sensitive data.
25. Test security boundaries and business workflows.
26. Measure test effectiveness beyond coverage where justified.
27. Review dependencies and supply-chain risks.
28. Verify backup restoration rather than merely checking backup existence.
29. Follow authorized incident-response and recovery procedures.
30. Preserve user changes and avoid unauthorized destructive actions.
31. Verify before claiming completion.
32. Report limitations and remaining risks honestly.
33. Prefer the smallest architecture that satisfies real requirements.

The objective is to build a backend that remains secure, maintainable, observable, and reliable under real operating conditions—not to maximize frameworks, dependencies, or architectural complexity.