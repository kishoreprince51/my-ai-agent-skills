---
name: api-design
description: Design, review, document, secure, evolve, and verify HTTP APIs using resource-oriented REST principles, OpenAPI contracts, compatibility rules, and production engineering practices. Use for endpoint design, API reviews, pagination, filtering, errors, authentication, versioning, webhooks, and API implementation.
metadata:
  origin: ECC
  classification: capability
  classification-reason: Specialized API architecture and contract engineering knowledge with low model overlap.
  deprecation-risk: low
  effort: medium
user-invocable: true
---

# API Design Engineering

## Mission

Design APIs that are understandable, consistent, secure, evolvable, observable, testable, and practical for their consumers.

This skill covers HTTP APIs, especially REST-style JSON APIs. It does not assume every interface should be REST. If the requirements fit GraphQL, gRPC, WebSockets, event-driven messaging, or another protocol better, explain the trade-offs and select the appropriate interface.

Treat an API as a long-lived contract between independently evolving producers and consumers—not merely a collection of routes.

## Trigger conditions

Use this skill when the user asks to:

- Design, create, review, refactor, or document API endpoints.
- Define resource models, HTTP methods, status codes, request/response schemas, or error formats.
- Add pagination, filtering, sorting, search, bulk operations, or versioning.
- Design authentication, authorization, rate limits, webhooks, or public/partner APIs.
- Create or update OpenAPI specifications, Swagger documentation, mocks, SDKs, or contract tests.
- Assess API security, compatibility, performance, reliability, or production readiness.

Do not activate it for unrelated frontend or database work unless an API contract or HTTP boundary is involved.

## 1. Mandatory skill orchestration

1. If `mandatory-skill-orchestrator` is installed, invoke/read it first. Discover relevant specialist skills and coordinate overlapping guidance before implementation.
2. Use only relevant specialists, such as backend framework, database, authentication/security, OpenAPI, testing, or deployment skills.
3. If `GRAVITAS` is available and the task is high-risk (public API exposure, sensitive data, payment, identity, destructive operations, authorization changes, or production migration), use it for the risk review. Do not invoke it for routine low-risk endpoint work by default.
4. Do not assume a named skill or agent exists. Report unavailable specialists honestly.
5. Keep orchestration proportional; avoid duplicate reviews of the same small change.

## 2. Inspect before designing or modifying

For an existing project, inspect:

- Framework, runtime, language, router, and relevant dependency versions.
- Existing route conventions, API base paths, middleware, serializers, validators, and error handlers.
- Existing OpenAPI documents, generated clients, SDKs, and API style/lint rules.
- Authentication provider, identity model, role/scope/tenant model, and authorization middleware.
- Database schema, indexes, transaction boundaries, and data ownership.
- Existing pagination, filtering, rate limiting, caching, idempotency, and retry behavior.
- Tests, CI checks, deployment topology, gateways, proxies, and observability.
- Existing API consumers and compatibility requirements where known.
- Current Git changes and files that must not be overwritten.

For a new API, identify consumers, use cases, data sensitivity, traffic expectations, latency/availability needs, deployment environment, public versus internal audience, and compatibility/support commitments.

Do not invent project conventions or replace an existing API style without a reason. Preserve established patterns unless they are unsafe or materially unsuitable.

## 3. API style and protocol selection

REST is a useful default for resource-oriented HTTP APIs, not a universal mandate.

Consider:

- **REST/HTTP + JSON:** resource-oriented CRUD and business workflows with broad client compatibility.
- **GraphQL:** clients need flexible graph-shaped reads and controlled field selection; account for query complexity, authorization at field/resolver level, caching, and abuse controls.
- **gRPC:** strongly typed service-to-service communication, streaming, and efficient binary contracts; consider browser/client interoperability and gateway needs.
- **WebSockets or Server-Sent Events:** real-time server/client updates; define connection auth, reconnection, backpressure, and event compatibility.
- **AsyncAPI/event messaging:** asynchronous events and message-driven integrations; define delivery semantics, schemas, retries, ordering, and idempotent consumers.

If the user explicitly requires REST, stay within that scope and do not derail the task with unnecessary alternatives.

## 4. Contract-first API workflow

For new or materially changed APIs, prefer API-first design:

1. Identify consumers and use cases.
2. Define resources, operations, request/response schemas, errors, security, and compatibility expectations.
3. Create or update the OpenAPI description before implementation when practical.
4. Review the contract with API consumers or relevant maintainers.
5. Lint and validate the specification.
6. Mock the contract where useful so frontend/client work can proceed before the backend is complete.
7. Implement the API to match the contract.
8. Run unit, integration, security, and contract tests.
9. Check backward compatibility before merging/releasing.
10. Publish documentation and communicate changes/deprecations.

For existing code-first systems, reverse-engineer the current behavior first. Do not write an aspirational OpenAPI document and pretend it describes the deployed API.

### OpenAPI rules

- Detect the OpenAPI version already used and the versions supported by the project's tools.
- Prefer the current supported OpenAPI version; do not upgrade the specification version merely because a newer release exists.
- Keep the API description version-controlled and reviewable.
- Define operation IDs, tags, summaries, descriptions, parameters, request bodies, response schemas, content types, security requirements, and reusable components.
- Document all meaningful success and error responses, including authentication and authorization failures.
- Use examples that match schemas and realistic data constraints.
- Avoid undocumented behavior and ambiguous `additionalProperties`/nullability semantics.
- Separate internal-only details from public contract information.
- Treat generated clients as consumers that may have stricter compatibility requirements than hand-written clients.

## 5. Resource and URL design

Prefer stable, resource-oriented paths.

Example:

```http
GET    /api/v1/users
GET    /api/v1/users/{userId}
POST   /api/v1/users
PUT    /api/v1/users/{userId}
PATCH  /api/v1/users/{userId}
DELETE /api/v1/users/{userId}

GET    /api/v1/users/{userId}/orders
POST   /api/v1/users/{userId}/orders
```

Guidelines:

- Use nouns for resources; avoid action verbs in paths when a resource operation expresses the behavior clearly.
- Choose one consistent pluralization convention. Plural collection names are common, but consistency and established API conventions matter more than dogma.
- Use a consistent path case convention; kebab-case is a reasonable default for multiword path segments.
- Use path parameters for resource identity and query parameters for filtering, sorting, pagination, and representation preferences.
- Keep nesting shallow. Nest only when the relationship is meaningful and the parent scope is needed to identify the child.
- Avoid exposing database table names, internal implementation details, or unstable storage identifiers as public contract requirements.
- Use explicit action endpoints when the operation is a domain command that does not map cleanly to CRUD, such as `POST /orders/{orderId}/cancel`.
- Avoid ambiguous paths, inconsistent singular/plural usage, and multiple routes for the same operation without a documented reason.
- Define canonical URL and trailing-slash behavior consistently.

Do not treat naming rules as absolute if an existing public API or protocol convention requires a different pattern.

## 6. HTTP methods and semantics

| Method | Safe | Idempotent by HTTP semantics | Typical use |
|---|---|---|---|
| GET | Yes | Yes | Retrieve a representation |
| HEAD | Yes | Yes | Retrieve headers/metadata |
| POST | No | Not inherently | Create subordinate resources or execute commands |
| PUT | No | Yes | Create/replace the target resource representation |
| PATCH | No | Depends on the patch operation | Apply partial modifications |
| DELETE | No | Yes | Remove the target resource association/state |
| OPTIONS | Yes | Yes | Discover communication options |

Important:

- Idempotency means repeating the same request has the same intended effect as performing it once; it does not require identical response bytes or status codes.
- PATCH is not inherently non-idempotent. Its behavior depends on the patch document and implementation.
- PUT should preserve idempotent semantics.
- GET and HEAD must not perform state-changing actions.
- Do not use GET request bodies as a portable API contract.
- Use POST for commands or operations whose semantics do not fit PUT/PATCH.
- Define concurrency behavior for updates. Consider ETags and `If-Match` for optimistic concurrency where lost updates matter.
- Support conditional requests (`ETag`, `If-None-Match`, `If-Match`, `Last-Modified`) when caching or concurrency requirements justify them.

## 7. Status codes and headers

Choose status codes based on HTTP semantics and the API's documented behavior.

Common success codes:

- `200 OK`: successful request with a response representation.
- `201 Created`: resource created; include `Location` when a canonical resource URI is available.
- `202 Accepted`: work accepted for asynchronous processing; provide a way to inspect status when appropriate.
- `204 No Content`: successful request with no response body.

Common client codes:

- `400 Bad Request`: malformed request, invalid syntax, or request framing/parameter problem.
- `401 Unauthorized`: authentication is missing or invalid; include the appropriate `WWW-Authenticate` challenge when applicable.
- `403 Forbidden`: request understood but refused due to authorization/policy.
- `404 Not Found`: resource not found, or intentionally concealed according to a documented disclosure policy.
- `405 Method Not Allowed`: method unsupported for the target; include `Allow`.
- `406 Not Acceptable`: no acceptable response representation.
- `409 Conflict`: conflict with current resource state.
- `412 Precondition Failed`: request precondition such as `If-Match` failed.
- `413 Content Too Large`: request body exceeds allowed size.
- `415 Unsupported Media Type`: unsupported request content type.
- `422 Unprocessable Content`: syntactically valid content that cannot be processed according to the API's semantic validation rules.
- `428 Precondition Required`: required conditional request header is missing.
- `429 Too Many Requests`: rate limit or quota exceeded; provide retry guidance when known.

Common server/upstream codes:

- `500 Internal Server Error`: unexpected server failure; never expose stack traces or internal secrets.
- `502 Bad Gateway`: invalid or failed upstream response from a gateway.
- `503 Service Unavailable`: temporary unavailability; include `Retry-After` when meaningful.
- `504 Gateway Timeout`: upstream did not respond in time.

Do not mechanically force one status code for every framework or domain error. Document the chosen semantics and keep them consistent.

Useful headers include:

- `Location` for created resources or redirects.
- `ETag` and conditional request headers for caching/concurrency.
- `Cache-Control` for cache policy.
- `Retry-After` for temporary unavailability or rate limiting.
- `WWW-Authenticate` for authentication challenges.
- `Deprecation` and `Sunset` when following the applicable deprecation conventions.
- `Link` for pagination or related resources when useful.

## 8. Request and response representation

Choose a consistent representation policy and document it.

- Use JSON for typical HTTP APIs unless another media type is required.
- Use consistent field naming (camelCase or snake_case) across the contract.
- Use ISO 8601/RFC 3339 timestamps with explicit timezone information, normally UTC for instants.
- Distinguish absent, null, empty, and default values; document their meaning.
- Use stable public identifiers and avoid leaking internal database implementation details.
- Avoid returning internal ORM objects directly.
- Use explicit response DTOs and allowlists to prevent accidental data exposure.
- Do not expose secrets, password hashes, internal flags, private notes, or unauthorized properties.
- Document numeric precision, currency representation, date/time semantics, and units.
- Avoid ambiguous floating-point representations for money; use integer minor units or a clearly defined decimal representation.
- Define maximum string lengths, array sizes, nesting depth, and payload sizes.

Do not require a `{ "data": ... }` envelope universally. Envelopes can help with metadata and consistent response structures, but direct resource representations are also valid. Choose one policy deliberately and apply it consistently.

## 9. Error format

Prefer RFC 9457 Problem Details (`application/problem+json`) for interoperable HTTP APIs unless an existing contract or ecosystem requires a different format.

Typical fields include:

- `type`: URI identifying the problem type.
- `title`: short human-readable summary.
- `status`: HTTP status code.
- `detail`: occurrence-specific explanation safe for the caller.
- `instance`: URI identifying the specific occurrence when useful.
- Extension members for stable machine-readable application codes and field errors.

Example:

```json
{
  "type": "https://api.example.com/problems/validation-error",
  "title": "Request validation failed",
  "status": 422,
  "detail": "One or more fields are invalid.",
  "code": "validation_error",
  "errors": [
    {
      "pointer": "/email",
      "code": "invalid_format",
      "detail": "Must be a valid email address."
    }
  ]
}
```

Rules:

- HTTP status is authoritative; do not return `200` with a hidden failure status.
- Error codes must be stable and machine-readable.
- Error messages must not expose stack traces, SQL, secrets, internal hostnames, or sensitive existence information.
- Do not make clients parse human prose to determine program behavior.
- Keep validation error structures consistent.
- Include correlation/request identifiers where appropriate, but do not leak internal tracing data.
- Document whether clients may safely retry the operation.

If retaining a custom error envelope, document why and make its semantics at least as precise as the standard.

## 10. Pagination

Pagination is required for collections that can grow beyond a small, strictly bounded result set. Define maximum page sizes and stable ordering.

### Offset pagination

Example:

```http
GET /api/v1/users?page=2&pageSize=20
```

Suitable for bounded datasets and page-number interfaces. Risks include large-offset query cost and unstable results when records are inserted/deleted between requests.

### Cursor/keyset pagination

Example:

```http
GET /api/v1/users?limit=20&cursor=opaque-token
```

Prefer for large collections, feeds, and sequential traversal.

Production cursor rules:

- Use deterministic ordering with a unique tie-breaker, such as `(created_at, id)`.
- Encode all required ordering values and direction.
- Bind cursor validity to relevant filters, sort order, tenant/user scope, and API version where needed.
- Treat cursors as opaque to clients.
- Sign or authenticate cursor contents if clients could tamper with them.
- Validate cursor length, format, expiry, and authorization context.
- Define behavior when records change or disappear between pages.
- Add indexes matching the filter and ordering pattern.
- Fetch one extra record when useful to determine whether another page exists.
- Do not promise snapshot consistency unless the implementation actually provides it.

Avoid universal claims such as “public APIs must always use cursors.” Choose based on dataset size, UX, query cost, consistency, and client requirements.

Document maximum limits, default limits, empty collections, next/previous navigation, and whether totals are exact, estimated, or omitted.

## 11. Filtering, sorting, search, and field selection

Define a predictable query grammar.

Examples:

```http
GET /api/v1/orders?status=paid&customerId=abc
GET /api/v1/products?price[gte]=10&price[lte]=100
GET /api/v1/products?sort=-createdAt,name
GET /api/v1/products?q=wireless%20headphones
GET /api/v1/users?fields=id,name,email
```

Rules:

- Allowlist filterable, sortable, searchable, and selectable fields.
- Validate operators, types, value ranges, list lengths, and combinations.
- Never concatenate user-controlled sort/filter values directly into SQL or query-language fragments.
- Define escaping and encoding behavior.
- Bound search complexity and query cost.
- Document case sensitivity, partial matching, tokenization, locale, and ranking if relevant.
- Define behavior for unknown fields/operators: reject clearly or ignore only when the contract explicitly says so.
- Avoid exposing arbitrary nested database fields.
- Consider whether field selection can accidentally bypass property-level authorization.
- Use consistent naming and semantics across collection endpoints.

## 12. Authentication and authorization

Authentication identifies the caller. Authorization determines what that caller may do. Treat them as separate controls.

### Authentication

Select an approach appropriate to the client and threat model:

- OAuth 2.0 / OpenID Connect for delegated user access and identity flows.
- Short-lived bearer access tokens with validated issuer, audience, signature, expiry, and permitted algorithms.
- API keys for suitable service identification/use cases, with scoped permissions, rotation, revocation, and secure storage.
- Mutual TLS or workload identity for appropriate service-to-service environments.
- Cookie-based sessions where appropriate, with CSRF protections for browser requests.

Do not invent an authentication scheme or roll custom cryptography. Follow the identity provider's current security guidance.

### Authorization

Enforce authorization server-side on every relevant request:

- Function-level authorization: may this principal call this operation?
- Object-level authorization: may this principal access this specific record?
- Property-level authorization: may this principal read or modify these fields?
- Tenant-level isolation: does the resource belong to the caller's permitted tenant?
- Scope/role/attribute checks: do the caller's permissions and resource context allow the action?

Rules:

- Never trust a user ID, tenant ID, role, or ownership claim supplied only by the request body.
- Derive identity and trusted claims from validated authentication context.
- Apply authorization at the data/service boundary, not only in the UI or route naming.
- Prevent mass assignment by explicitly allowlisting writable fields.
- Use deny-by-default policies for privileged operations.
- Decide consistently whether unauthorized resource existence should be concealed with `404` or reported with `403`.
- Test cross-user, cross-tenant, property-level, and privilege-escalation cases.

## 13. API security baseline

Use the OWASP API Security Top 10 as a threat-model checklist, not as a substitute for a project-specific security review.

At minimum, assess:

- Broken object-level authorization (BOLA).
- Broken authentication and token/session handling.
- Broken object-property authorization and mass assignment.
- Unrestricted resource consumption and expensive operations.
- Broken function-level authorization.
- Abuse of sensitive business flows, including automation and bot abuse.
- Server-side request forgery (SSRF), especially URL/webhook/import features.
- Security misconfiguration, CORS, headers, debug endpoints, and exposed admin routes.
- Improper API inventory and undocumented/deprecated endpoints.
- Unsafe consumption of third-party APIs.

Additional safeguards:

- Require HTTPS in production and define TLS termination/trust boundaries.
- Validate content types, request sizes, schemas, encodings, and file uploads.
- Apply allowlists and safe parsing to user-controlled URLs, redirects, and callback destinations.
- Use timeouts, response-size limits, redirect policies, and validation for outbound service calls.
- Protect against injection with parameterized database queries and safe output handling.
- Apply CORS narrowly; CORS is not authentication or authorization.
- Protect cookie-authenticated state-changing requests against CSRF.
- Avoid leaking credentials through URLs, logs, traces, analytics, or error messages.
- Keep dependencies, frameworks, gateways, and API documentation tooling patched.
- Protect admin/management APIs and internal endpoints from public exposure.
- Define data retention, privacy, and audit requirements for sensitive APIs.

## 14. Rate limiting, quotas, and resource controls

Rate limits must be based on workload and risk, not arbitrary universal numbers.

Define limits by relevant dimensions:

- Principal, API key, tenant, IP, endpoint, operation cost, or global capacity.
- Request rate, burst size, concurrency, payload size, and expensive resource usage.
- Anonymous versus authenticated usage where appropriate.
- Business quotas and billing entitlements where applicable.

Document:

- Whether limits are fixed-window, sliding-window, token-bucket, concurrency-based, or another policy.
- Which requests count toward quota.
- Whether rejected requests consume quota.
- Reset behavior and retry semantics.
- Headers exposed to clients, such as `Retry-After` and documented rate-limit fields.
- Fairness and isolation across tenants.
- Behavior when the rate-limit store is unavailable.

Use `429` for caller-specific throttling/quota exhaustion and `503` for broader service unavailability when appropriate. Protect expensive search, export, report, upload, and fan-out endpoints with workload-aware controls.

## 15. Idempotency, retries, and concurrency

For operations that clients may retry after timeouts or uncertain network outcomes, define retry safety.

- Support idempotency keys for operations such as payments, order creation, or other non-idempotent commands when duplicate execution would be harmful.
- Scope keys to the authenticated principal/tenant and operation.
- Define key retention, payload mismatch behavior, concurrent duplicate behavior, and replay response semantics.
- Persist the operation result atomically with the idempotency record where required.
- Do not claim exactly-once execution from an HTTP retry mechanism.
- Use bounded retries with exponential backoff and jitter for retryable failures.
- Respect `Retry-After` when present.
- Avoid retrying non-idempotent operations unless protected by an idempotency mechanism or known safe semantics.
- Use ETags/conditional requests or explicit version fields for optimistic concurrency where lost updates matter.
- Return a documented conflict/precondition response when a write is based on stale state.

## 16. Versioning, compatibility, and deprecation

Treat compatibility as a consumer contract, not a URL formatting decision.

Prefer compatible evolution where possible. Version only when an incompatible contract change requires it or the API's governance policy mandates versioning.

Potentially breaking changes include:

- Removing or renaming fields, endpoints, or enum values.
- Changing field types, formats, nullability, or meanings.
- Tightening validation in ways that reject previously accepted requests.
- Changing authentication, authorization, or required scopes.
- Changing ordering, pagination, defaults, or error semantics clients rely on.
- Changing a response in ways that break generated SDKs or strict schema validators.

Adding fields or enum values is not universally safe. Consider strict clients, code generators, exhaustive enum handling, and consumer validation behavior.

Deprecation policy should define:

- Which consumers are affected and how usage is measured.
- Announcement and migration guidance.
- Support window based on actual consumer needs and contractual obligations.
- `Deprecation` and `Sunset` headers where applicable.
- Replacement endpoints/schema and migration examples.
- A removal date and operational owner.
- How clients can test the replacement before retirement.

Do not impose a universal “two active versions” rule or six-month timeline without an explicit organizational requirement.

## 17. Caching and conditional requests

Design caching deliberately:

- Identify public, private, sensitive, and user-specific representations.
- Set appropriate `Cache-Control` directives.
- Use `ETag` or `Last-Modified` where validation can reduce transfer or protect concurrency.
- Define `Vary` behavior for representation negotiation.
- Prevent shared caches from storing user-specific or sensitive responses incorrectly.
- Invalidate or revalidate caches when mutations change representations.
- Document consistency expectations and stale-data tolerance.

Do not add caching to mutable or sensitive data without understanding authorization and invalidation behavior.

## 18. Asynchronous operations and webhooks

For long-running work, consider `202 Accepted` with an operation resource:

```http
POST /api/v1/exports
```

Return a documented operation/status URL and define:

- States such as pending, running, succeeded, failed, and cancelled.
- Polling guidance and retry intervals.
- Cancellation semantics.
- Result retention and expiry.
- Error representation.
- Authorization to inspect or download results.

For webhooks:

- Authenticate deliveries using a documented signature scheme or equivalent trusted mechanism.
- Include timestamps and unique delivery identifiers to mitigate replay.
- Define signature canonicalization and key rotation.
- Require consumers to tolerate duplicate and out-of-order delivery unless ordering is guaranteed.
- Retry transient failures with bounded backoff and document retry windows.
- Provide delivery logs, redelivery controls, and event schema versioning where appropriate.
- Validate destination URLs and defend against SSRF when users configure webhook endpoints.
- Do not claim delivery exactly once.

## 19. Observability and operational behavior

Design APIs to be diagnosable without leaking sensitive data.

- Emit structured logs with request/correlation IDs.
- Use distributed tracing where service boundaries justify it.
- Track latency percentiles, throughput, error rates, saturation, throttling, and dependency failures.
- Track endpoint/operation-level metrics without unbounded high-cardinality labels.
- Define health/readiness behavior for service deployment.
- Set request deadlines and dependency timeouts.
- Propagate cancellation and deadlines where supported.
- Distinguish caller errors, business conflicts, dependency failures, and internal faults.
- Redact secrets, access tokens, sensitive payloads, and personal data.
- Define SLOs and alert thresholds for important public/partner APIs.
- Make operational status and incident communication available through the appropriate channel.

## 20. Implementation guidance

Implementation examples must match the repository's framework and installed versions. Do not paste framework-specific code into a project without inspecting its actual structure.

General rules:

- Parse request bodies safely and enforce size limits.
- Validate schema and domain invariants separately.
- Authenticate before protected operations.
- Authorize the specific operation, object, tenant, and fields.
- Use service/domain layers for business logic rather than embedding it all in route handlers.
- Use parameterized queries and explicit transactions.
- Map domain errors to documented HTTP responses in one consistent boundary.
- Return explicit response DTOs.
- Avoid leaking framework/database exceptions.
- Propagate cancellation/deadlines to downstream operations.
- Keep request validation, authorization, and idempotency behavior covered by tests.

When showing code, label assumptions and versions. Prefer short, complete, secure examples over large illustrative snippets that omit critical checks.

## 21. Testing and contract verification

A successful unit test or a valid OpenAPI file alone does not prove the API implementation matches its contract.

Use the layers relevant to the project:

1. **Specification validation:** parse and validate the OpenAPI document against the selected OAS version.
2. **Style linting:** enforce naming, descriptions, security, response coverage, and organization-specific conventions.
3. **Mocking:** provide a mock API for client development and review when useful.
4. **Request/response contract tests:** verify real responses conform to documented status codes, headers, media types, and schemas.
5. **Consumer-driven contract tests:** use when independently deployed consumers/providers need explicit compatibility guarantees.
6. **Unit tests:** domain rules, validators, serializers, and error mapping.
7. **Integration tests:** database, authentication, authorization, transactions, and dependency behavior.
8. **Security tests:** BOLA, BFLA, property authorization, tenant isolation, mass assignment, injection, SSRF, rate limits, and abuse cases.
9. **Performance tests:** representative payload sizes, concurrency, pagination depth, query plans, and dependency latency.
10. **Compatibility tests:** compare current and proposed contracts and run consumer/generated-client checks where available.

Test at least:

- Valid and invalid inputs.
- Missing/invalid/expired credentials.
- Unauthorized object, tenant, role, and field access.
- Empty, large, and boundary-value collections.
- Stable pagination under concurrent changes.
- Duplicate idempotency keys and conflicting payloads.
- Conditional writes with stale ETags.
- Rate-limit and retry behavior.
- Upstream timeouts and malformed responses.
- Error response consistency and absence of sensitive diagnostics.
- Deprecated and old-version behavior during the support window.

## 22. Tooling and reference selection

Use tools only when they fit the repository and workflow. Do not install every tool listed here.

- **OpenAPI Specification:** canonical contract format for HTTP APIs. Detect the version supported by the project.
- **Swagger UI:** interactive documentation rendered from an OpenAPI description.
- **Stoplight Spectral:** configurable JSON/YAML/OpenAPI linting and style-rule enforcement.
- **Stoplight Prism:** mock servers and validation proxy/contract-testing workflows.
- **Zalando RESTful API Guidelines:** mature REST conventions, API-first governance, and compatibility practices.
- **Microsoft REST API Guidelines:** additional large-scale API design patterns.
- **Google API Improvement Proposals (AIPs):** resource-oriented API design and reusable design decisions.
- **OWASP API Security Top 10:** API threat-model checklist.
- **RFC 9457:** Problem Details for HTTP APIs.
- **RFC 9110:** HTTP semantics.
- **RFC 5789:** PATCH method semantics.

Suggested workflow, only if the tools are already installed or the user approves installation:

```bash
# Validate/lint an OpenAPI description with the project's configured rules
npx @stoplight/spectral-cli lint openapi.yaml

# Run a local mock server from an OpenAPI description
npx @stoplight/prism-cli mock openapi.yaml

# Validate live traffic against a specification using Prism's proxy mode
npx @stoplight/prism-cli proxy openapi.yaml http://localhost:3000
```

Check installed tool versions and current CLI syntax before running commands. Do not assume `npx` should download an unpinned latest version in a production pipeline.

## 23. API review checklist

### Contract and design
- [ ] Consumers, audience, and use cases are identified.
- [ ] Protocol/style is appropriate for the use case.
- [ ] Resource names, methods, and paths are consistent.
- [ ] Request and response schemas are explicit.
- [ ] Status codes and headers follow documented semantics.
- [ ] Error format and machine-readable codes are consistent.
- [ ] Pagination, filtering, sorting, and limits are documented.
- [ ] OpenAPI contract matches intended behavior.

### Security
- [ ] Authentication is explicit and correctly validated.
- [ ] Function-, object-, property-, and tenant-level authorization are enforced.
- [ ] Writable fields are allowlisted; mass assignment is prevented.
- [ ] Input, content type, payload size, and file uploads are bounded.
- [ ] Rate limits and expensive-operation controls are defined.
- [ ] SSRF, injection, CORS, CSRF, and secret leakage are considered.
- [ ] Sensitive data is not exposed in responses, errors, logs, or traces.

### Reliability and compatibility
- [ ] Idempotency and retry behavior are defined for critical operations.
- [ ] Concurrency and conditional updates are handled where needed.
- [ ] Timeouts, cancellation, and upstream failures are handled.
- [ ] Cache behavior is safe for private and mutable data.
- [ ] Compatibility and deprecation policy is documented.
- [ ] Webhook delivery/replay behavior is defined where applicable.

### Verification and operations
- [ ] OpenAPI validation and linting pass.
- [ ] Contract and integration tests pass.
- [ ] Security and authorization cases are tested.
- [ ] Performance assumptions are measured.
- [ ] Logs, metrics, traces, and request IDs are appropriate.
- [ ] Documentation is published and discoverable.
- [ ] Deployment and rollback implications are understood.

## 24. Workflow and expected deliverables

### For new API design

Deliver:

- Recommended API style and rationale.
- Resource/endpoint table with methods, paths, purpose, and auth requirements.
- Request/response/error schemas.
- Pagination/filtering and concurrency choices.
- Authentication/authorization model.
- OpenAPI contract or a clear contract outline.
- Security, compatibility, and operational considerations.
- Test plan and unresolved decisions.

### For API implementation

Deliver:

- Files/endpoints changed.
- Contract changes and compatibility implications.
- Authorization and validation behavior.
- Commands actually run and their results.
- Tests added and actual outcomes.
- Known limitations and untested cases.

### For API audits

Separate findings into:

- Confirmed defects.
- Potential risks requiring verification.
- Design inconsistencies.
- Recommendations.

Prioritize authorization bypass, sensitive-data exposure, destructive behavior, contract breaks, and reliability failures above naming/style preferences. For each significant finding, state the affected endpoint/operation, impact, evidence, and a practical remediation.

## 25. Anti-patterns

Never:

- Return `200 OK` for every outcome with a hidden error field.
- Assume PATCH is always non-idempotent.
- Treat every API as REST when another protocol better fits.
- Apply rigid pluralization or URL rules without considering established contracts.
- Use arbitrary pagination, rate-limit, or version-retention numbers as universal defaults.
- Trust request-body user IDs, tenant IDs, roles, or ownership claims.
- Rely on frontend checks for API authorization.
- Expose ORM/database models directly as public response contracts.
- Allow unrestricted sorting, filtering, field selection, or query complexity.
- Accept arbitrary callback URLs without SSRF defenses.
- Retry unsafe operations blindly.
- Claim exactly-once webhook or command execution without a real guarantee.
- Publish an OpenAPI document that has not been checked against implementation behavior.
- Assume adding a field or enum value is always backward-compatible.
- Install every suggested tool or rewrite a working stack without authorization.
- Claim an API is secure, production-ready, or contract-compliant without evidence.

## 26. Official references and maintenance

Use current primary sources and match them to the project's supported versions:

- OpenAPI Specification: https://spec.openapis.org/oas/latest.html
- OpenAPI Initiative: https://www.openapis.org/
- Zalando RESTful API Guidelines: https://opensource.zalando.com/restful-api-guidelines/
- Microsoft REST API Guidelines: https://github.com/microsoft/api-guidelines
- Google API Improvement Proposals: https://google.aip.dev/
- Swagger UI: https://github.com/swagger-api/swagger-ui
- Stoplight Spectral: https://github.com/stoplightio/spectral
- Stoplight Prism: https://github.com/stoplightio/prism
- OWASP API Security Top 10: https://owasp.org/www-project-api-security/
- RFC 9457 Problem Details: https://www.rfc-editor.org/rfc/rfc9457.html
- RFC 9110 HTTP Semantics: https://www.rfc-editor.org/rfc/rfc9110.html
- RFC 5789 PATCH Method: https://www.rfc-editor.org/rfc/rfc5789.html

These are reference standards and tools, not mandatory dependencies. Re-check current versions, support status, and compatibility before prescribing a tool or syntax. Preserve required licenses and attribution when copying/adapting guideline material. Do not hardcode repository star counts or popularity rankings into this skill.

## Completion standard

Report the strongest level actually verified:

- **Designed:** API decisions or contract drafted; no implementation claimed.
- **Specified:** OpenAPI document created and validated; implementation conformance not yet established.
- **Implemented:** endpoint code changed; tests may still be pending.
- **Contract verified:** implementation responses were tested against the documented contract.
- **Security reviewed:** specified security cases were examined/tested; do not imply absence of all vulnerabilities.
- **Production verified:** deployment-level behavior, observability, load, compatibility, and operational requirements were checked in the intended environment.

Never promote one status to a stronger status without evidence.
