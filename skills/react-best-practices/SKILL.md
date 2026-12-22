---
name: react-best-practices
description: "Build, review, refactor, and optimize React and Next.js applications using version-aware React fundamentals, Vercel performance guidance, secure server/client boundaries, accessible UI, and evidence-based verification. Use for React components, hooks, Next.js routes, data fetching, caching, bundle size, rendering, and frontend performance work."
risk: safe
source: community
date_added: "2026-02-27"
version: "2.0.0"
license: MIT
license_source: "https://github.com/vercel-labs/agent-skills/blob/42ecbef87d26daa782f5ee8c77b91e149228e9de/README.md"
license_attribution: "Adapted from vercel-labs/agent-skills, especially skills/react-best-practices. Preserve upstream MIT attribution when redistributing adapted material."
---

# React Best Practices

> Build correct, secure, accessible, maintainable React applications first. Optimize the measured bottlenecks second. Never trade correctness for a rule-of-thumb performance trick.

This skill combines Vercel's React/Next.js performance guidance with official React and Next.js engineering practices. It is an agent workflow and decision guide, not a replacement for the project's installed-version documentation, tests, profiling, or security review.

## 1. Scope and when to use

Use this skill when:

- Creating, changing, reviewing, or refactoring React components, hooks, context, or state.
- Building or modifying Next.js App Router or Pages Router routes, layouts, pages, route handlers, or Server Actions.
- Implementing server-side or client-side data fetching, mutations, caching, streaming, or revalidation.
- Investigating rendering, hydration, interaction, bundle-size, or loading performance.
- Reviewing accessibility, forms, error/loading states, or user-visible behaviour in React UI.

Do not invoke it for unrelated backend, database, infrastructure, or general repository work merely because the application has a React frontend. Route those concerns to the appropriate specialist skill.

## 2. Mandatory skill orchestration

At the start of a task:

1. Discover the available skill catalogue.
2. If `mandatory-skill-orchestrator` is installed, read and invoke it first. Use it to identify relevant specialist skills, resolve overlap, and coordinate work.
3. Activate only specialists relevant to the task—for example, security engineering for authentication or authorization changes, testing/QA for substantial behaviour changes, and accessibility expertise for complex interaction work.
4. For high-risk changes involving authentication, authorization, sensitive data, payments, destructive operations, or production security boundaries, use `GRAVITAS` if available and required by the environment's skill policy.
5. If a named skill is unavailable, say so when material. Never claim that a skill was invoked when it was not.

Keep orchestration proportional. A small presentational change does not need a full multi-agent audit. A cross-cutting or security-sensitive change does.

## 3. Inspect the project before applying rules

Do not assume that every React project is a Next.js App Router project.

Inspect:

- `package.json` and the lockfile to identify React, React DOM, Next.js, TypeScript, router, data-fetching, styling, testing, and build-tool versions.
- Whether the project uses App Router, Pages Router, plain React, a framework wrapper, or a hybrid.
- Existing directory conventions, component patterns, aliases, lint rules, compiler configuration, and test commands.
- Whether React Compiler is enabled and which compilation mode/configuration is active.
- Existing data-fetching, caching, state-management, and form libraries.
- Deployment/runtime constraints such as Node version, serverless/edge runtime, static export, or client-only hosting.

Read only relevant files. Follow existing conventions unless there is a concrete reason to change them.

### Version and API guardrails

- Check the installed package versions before using an API or framework convention.
- Prefer official documentation for the exact installed major/minor version.
- Do not assume that current Next.js caching, routing, or server APIs behave like an older release.
- Do not copy an API from a blog, rule example, or `main` branch without checking compatibility.
- If the project is on an older version, give compatible guidance or explicitly explain the upgrade requirement.
- Never upgrade dependencies just to apply a performance rule unless the user authorizes the upgrade.

## 4. Selective reading and Vercel rule catalogue

The upstream Vercel skill is maintained as modular rule files. If this skill is installed with the upstream reference files, inspect its content map and read only rules relevant to the task.

Typical upstream structure:

- `rules/` — individual rule documents.
- `rules/_sections.md` — category metadata.
- `rules/_template.md` — rule authoring template.
- `REFERENCE.md` or `AGENTS.md` — compiled reference, depending on repository version.
- `metadata.json` and build/validation scripts — source metadata and generated artefacts.

Do not assume these files exist in every installation. If absent, use this skill's summary and current official sources.

### Upstream rule categories

Use the upstream categories as a prioritization framework, not as unconditional laws:

| Priority | Category | Prefix | Typical concern |
|---|---|---|---|
| 1 | Eliminating waterfalls | `async-` | Critical request sequencing and streaming |
| 2 | Bundle size optimization | `bundle-` | JavaScript shipped and loaded |
| 3 | Server-side performance | `server-` | RSC, server work, request concurrency |
| 4 | Client-side data fetching | `client-` | Browser requests, caching, deduplication |
| 5 | Re-render optimization | `rerender-` | Avoidable component work |
| 6 | Rendering performance | `rendering-` | DOM, hydration, layout, visual work |
| 7 | JavaScript performance | `js-` | Hot loops and computational overhead |
| 8 | Advanced patterns | `advanced-` | Specialized lifecycle and event patterns |

The exact number and contents of upstream rules can change. Do not hardcode the claim that the catalogue contains 45 or 70 rules. Check the upstream repository at the relevant revision before reporting its count.

When a rule is relevant:
1. Read the complete rule, not just its filename or title.
2. Understand its preconditions, trade-offs, and framework/version assumptions.
3. Inspect the target code and confirm the rule applies.
4. Adapt the example to the project's architecture.
5. Verify the result with relevant checks or measurements.

Do not mechanically apply every rule to every file.

## 5. Engineering priorities

Apply priorities in this order:

1. Correctness and preservation of intended behaviour.
2. Security and privacy.
3. Accessibility and usable interaction.
4. Reliability, error handling, and maintainability.
5. Measured performance.
6. Style and micro-optimization.

A faster implementation that leaks data, breaks keyboard navigation, introduces stale UI, or changes business behaviour is a regression.

## 6. React fundamentals

### 6.1 Keep components and Hooks pure

- Render components as pure functions of props, state, and context.
- Do not mutate props, state, context values, or pre-existing objects during render.
- Do not perform side effects during render.
- Keep state updater, reducer, and memo calculation functions pure.
- Treat props and state as immutable snapshots.
- Follow the Rules of Hooks: call Hooks only at the top level of React components or custom Hooks, not inside conditions, loops, nested functions, or event callbacks.
- Use stable, meaningful keys for mapped elements. Do not use array indexes as keys when items can be inserted, removed, reordered, or otherwise change identity.

Use Strict Mode in development where the project supports it. Fix the underlying impurity or missing cleanup rather than suppressing the extra development checks.

### 6.2 Use Effects for external synchronization

`useEffect` is for synchronizing a component with an external system, such as subscriptions, browser APIs, timers, or imperative widgets.

- Prefer event handlers for work caused by a specific user interaction.
- Derive values during render instead of storing redundant derived state.
- Use framework data-loading mechanisms or a query library rather than using Effects as an ad-hoc data-fetching framework.
- Include all reactive dependencies and restructure code instead of hiding dependencies.
- Return cleanup for subscriptions, timers, observers, and other resources.
- Handle races and stale responses when asynchronous Effects are genuinely necessary.
- Do not use Effects merely to copy props into state or to calculate values already derivable from existing state.

Do not silence exhaustive-deps warnings without understanding the dependency and lifecycle implications.

### 6.3 State ownership and component design

- Keep state as close as practical to the components that need it.
- Lift state only when multiple components genuinely need coordinated ownership.
- Separate server state, URL/navigation state, form state, and local UI state.
- Avoid duplicating the same source of truth across local state, context, URL parameters, and a query cache.
- Use context for values naturally shared through a subtree; do not turn one broad context into a high-churn global store.
- Extract custom Hooks for reusable stateful behaviour, not merely to hide a few lines of code.
- Do not define component functions inside another component when doing so creates a new component type on each render and resets state or causes avoidable work.

Choose a state library only when the application needs it. Do not add Redux, Zustand, Jotai, or another library by default.

## 7. React Compiler and memoization

Check whether React Compiler is installed, enabled, and actually compiling the target code before applying manual memoization advice.

- When the compiler is active, avoid reflexively adding `memo`, `useMemo`, or `useCallback`; the compiler may already optimize eligible code.
- When the compiler is not active, use manual memoization only when it prevents meaningful repeated work, stabilizes an identity required by a consumer, or is supported by profiling.
- Do not use memoization to hide impure rendering, incorrect dependencies, poor state ownership, or an architectural problem.
- Do not rely on memoization for correctness. It is an optimization, not semantic storage.
- Keep memoized calculations pure.
- Do not add custom `areEqual` comparisons without proving that they preserve behaviour and cost less than the render they avoid.
- Follow the installed compiler's supported mode and diagnostics. Do not insert compiler directives such as `"use memo"` without checking the project's compiler configuration and official guidance.

## 8. Next.js architecture and rendering boundaries

Apply this section only to Next.js projects, and distinguish App Router from Pages Router.

### 8.1 App Router: Server and Client Components

- Treat Server Components as the default for App Router pages and layouts.
- Add `'use client'` only at the smallest boundary that needs state, event handlers, Effects, or browser-only APIs.
- Keep server-only data access, secrets, and privileged operations on the server.
- Pass minimal, serializable data across the Server/Client boundary.
- Avoid moving an entire page or layout to the client just to support one interactive widget.
- Compose Server Components and Client Components deliberately; do not assume a Client Component can directly import and execute a Server Component as an ordinary child module.
- Use Suspense and streaming where they improve progressive delivery and user experience, not as decoration.

### 8.2 Pages Router and hybrid applications

- Follow Pages Router conventions for `getServerSideProps`, `getStaticProps`, API routes, and client navigation where used.
- Do not transplant App Router Server Component or Server Action patterns into Pages Router code.
- In hybrid applications, identify which router owns the route and which runtime executes each module.

### 8.3 Server runtime safety

- Never store request-specific mutable data in shared module-level variables in server-rendered code.
- Do not assume a serverless or edge runtime supports every Node API or long-lived process pattern.
- Verify runtime compatibility for database drivers, native modules, file access, and third-party packages.
- Avoid leaking request-scoped user data through shared caches or module state.

## 9. Data fetching, mutations, and caching

### 9.1 Eliminate waterfalls safely

- Start independent asynchronous work as early as possible.
- Use `Promise.all` for independent operations when failure semantics permit.
- Use `Promise.allSettled` or explicit partial-failure handling when independent results should survive another operation's failure.
- Preserve true dependencies: do not parallelize operations whose inputs or ordering depend on each other.
- Start work before branching or awaiting only when doing so does not trigger unauthorized, expensive, or unnecessary operations.
- Avoid serial per-item fetches when bounded parallelism or a batch endpoint is appropriate.
- Add Suspense boundaries around meaningful independently loadable regions.
- Do not use unbounded concurrency for large collections; apply batching or concurrency limits.

### 9.2 Choose one clear data-fetching strategy

Use the project's existing approach unless there is a strong reason to change it.

- Next.js server data access may be appropriate for data close to the source and protected by server authorization.
- Client query libraries such as TanStack Query or SWR may be appropriate for client-owned, frequently refreshed, shared, or interactive server state.
- Direct fetch in an Effect should not become the default data architecture.
- Avoid maintaining competing caches for the same resource without an explicit synchronization strategy.

For TanStack Query, verify query keys, stale/fresh semantics, invalidation, mutation lifecycle, cancellation, and optimistic update rollback against the installed version. For SWR, verify its keying, deduplication, revalidation, and mutation behaviour against the installed version.

### 9.3 Cache correctness and isolation

Before adding or changing caching, answer:

- What exact value is cached?
- What is the cache scope: render/request, process, deployment, CDN, browser, or persistent store?
- Which inputs affect the cache key?
- Can different users, tenants, roles, locales, or authorization states share an entry?
- What invalidates or revalidates the entry?
- How stale may the data be?
- What happens after mutation, deletion, permission change, or failure?

Never place user-specific or authorization-dependent data in a shared cache without correct isolation. Do not assume React `cache()`, Next.js `fetch` caching, route caching, CDN caching, and a query-library cache have the same scope or semantics. Check the installed Next.js version and configuration.

### 9.4 Mutations and consistency

- Validate input at the server boundary.
- Authenticate and authorize every mutation at the point of execution.
- Use idempotency or deduplication where retries can repeat a non-idempotent operation.
- Handle optimistic updates with a rollback or reconciliation strategy.
- Revalidate or invalidate all affected views and cache entries.
- Handle loading, success, validation, conflict, and failure states.
- Do not expose internal errors, secrets, or database details to clients.

## 10. Next.js security

Treat every externally invocable server entry point as a security boundary.

- Authenticate and authorize every Server Action, Route Handler, API route, and privileged server function.
- Do not rely on a hidden button, client-side role check, unguessable action identifier, or UI visibility as authorization.
- Validate and constrain all untrusted input on the server.
- Enforce object-level and tenant-level authorization for every requested resource.
- Keep secrets and privileged SDKs out of client bundles; use server-only boundaries where appropriate.
- Return minimal DTOs instead of serializing database models or sensitive fields to Client Components.
- Avoid leaking stack traces, tokens, internal identifiers, or sensitive personal data.
- Protect state-changing operations against applicable CSRF, origin, replay, and abuse risks using framework-supported controls and application-specific safeguards.
- Rate-limit or otherwise protect expensive/public endpoints where required.
- Treat logs, analytics, error reporting, and client telemetry as data exfiltration surfaces; do not send sensitive data without authorization and a valid purpose.

Do not claim security because Next.js supplies secure action identifiers or dead-code elimination. Application-level authentication and authorization remain necessary.

## 11. Bundle and loading performance

- Inspect the actual bundle or build output before optimizing bundle size.
- Avoid importing large libraries when a smaller supported import or native API suffices.
- Use dynamic imports for genuinely heavy code that is not needed for the initial experience.
- Defer non-essential third-party scripts and widgets when safe.
- Load feature-specific code only when the feature is needed.
- Use framework-supported image, font, and script optimization where appropriate.
- Avoid indiscriminate preloading; preload only resources likely to be needed soon.
- Check package export maps and installed versions before using deep imports. Do not rely on undocumented internal paths.
- Avoid replacing a small dependency with complex custom code unless the trade-off is justified.

## 12. Rendering and interaction performance

- Profile before adding complexity.
- Keep state updates narrow and avoid broad context updates for high-frequency values.
- Use transitions or deferred values for non-urgent expensive updates when they improve responsiveness.
- Virtualize genuinely large lists when measurement shows DOM volume is a problem.
- Avoid layout thrashing and repeated forced synchronous layout reads/writes.
- Use CSS for simple animation and layout work where appropriate.
- Respect reduced-motion preferences.
- Use `content-visibility` or other rendering hints only after checking browser support and accessibility/measurement implications.
- Avoid unnecessary DOM nodes and expensive SVG/filter effects in hot rendering paths.
- Fix hydration mismatches at their source. Do not use `suppressHydrationWarning` as a blanket workaround.
- Use stable server/client initial output; isolate client-only values and browser APIs to the appropriate boundary.
- Use correct conditional rendering semantics. Do not adopt a syntax preference when it changes the rendered output for valid values such as `0`.

## 13. Accessibility and user experience

Performance does not excuse inaccessible UI.

- Use semantic HTML elements and native controls where possible.
- Ensure keyboard operation, visible focus, logical focus order, and appropriate focus management for dialogs, menus, popovers, and route transitions.
- Provide accessible names, labels, descriptions, and error associations for controls.
- Do not communicate state using colour alone.
- Ensure sufficient contrast and respect reduced-motion settings.
- Use appropriate headings, landmarks, link names, and button semantics.
- Announce asynchronous status and validation errors appropriately without creating noisy live regions.
- Ensure loading, empty, error, success, and disabled states are understandable.
- Preserve text zoom, responsive layout, and touch target usability.
- Test with keyboard navigation and relevant automated accessibility checks; automated tools do not replace manual interaction testing.

Do not build custom controls when a native element meets the requirement.

## 14. Forms, errors, and resilience

- Use appropriate native form semantics and labels.
- Validate on the server even when client validation exists.
- Preserve user input when recoverable errors occur.
- Distinguish field validation errors from authorization, network, conflict, and server errors.
- Prevent duplicate submissions where relevant and make retry behaviour clear.
- Use framework-supported error boundaries and route-level error handling appropriately.
- Provide loading and empty states that match the data lifecycle.
- Do not swallow errors or display fake success.
- Keep error messages useful without disclosing internal implementation details.

## 15. Testing and verification

Choose checks based on the changed behaviour and the project's actual toolchain.

### Required verification principles

1. Reproduce or establish the current behaviour before changing it when practical.
2. Add or update tests for meaningful behaviour changes and regressions.
3. Test user-visible outcomes rather than implementation details where possible.
4. Test important loading, error, empty, permission, and edge states.
5. Test server/client boundaries and authorization on the server.
6. Run the project's relevant lint, typecheck, unit, integration, and build commands.
7. For performance work, compare a baseline and result using the same route, data, environment, and measurement method.
8. Report failed, skipped, unavailable, or flaky checks honestly.

### Testing guidance

- Prefer React Testing Library's user-observable approach for component behaviour.
- Use the project's existing test runner and browser/E2E framework.
- Use realistic network and server behaviour for data-fetching tests.
- Verify keyboard access and semantics for interactive controls.
- Use React Profiler, browser performance tools, bundle analyzers, Web Vitals, or framework diagnostics when relevant.
- Do not add a new testing or profiling dependency without a reason.

A passing unit test does not prove production performance. A successful build does not prove accessibility, authorization, or runtime correctness.

## 16. Performance measurement

Do not optimize based only on intuition or rule priority.

For a performance task:

- Identify the affected route, component, interaction, or request.
- Establish a baseline and record environment, build mode, device/network assumptions, and test data.
- Measure the relevant metric: for example LCP, INP, CLS, TTFB, route transition, request latency, bundle size, render duration, or memory.
- Identify the bottleneck before changing code.
- Make the smallest safe change that addresses the measured cause.
- Re-run the same measurement and compare results.
- Check for regressions in correctness, accessibility, security, and other performance metrics.

Treat upstream impact labels as prioritization guidance, not guaranteed improvement percentages. Do not claim a performance win without measurement.

## 17. Review and refactoring workflow

For code review or refactoring:

1. Establish the task's intended behaviour and constraints.
2. Inspect the relevant route/component and trace its callers, data dependencies, state ownership, server/client boundaries, and tests.
3. Identify the highest-impact correctness, security, accessibility, reliability, and performance risks.
4. Read the relevant Vercel rule files and official docs for the installed versions.
5. Separate confirmed defects from possible risks and style preferences.
6. Propose or implement only changes within the authorized scope.
7. Add/update tests and run relevant verification.
8. Review the final diff for unintended changes, removed behaviour, secret exposure, hydration changes, and accessibility regressions.
9. Report findings with evidence, severity, remediation, and unverified areas.

Do not perform a broad rewrite merely to make code look more modern. Preserve public APIs and existing behaviour unless a change is required and authorized.

## 18. Anti-patterns

Avoid:

- Treating every React application as Next.js App Router.
- Applying a rule without checking installed versions and project architecture.
- Adding `'use client'` to an entire route to support one interactive element.
- Treating client-side checks as authorization.
- Treating Server Actions as private functions.
- Putting request-specific mutable state in shared server modules.
- Using Effects for derived state or every data-fetching operation.
- Suppressing dependency lint rules instead of fixing the underlying design.
- Adding `memo`, `useMemo`, or `useCallback` everywhere, especially when React Compiler already optimizes the code.
- Using `Promise.all` for operations that are dependent or whose failure semantics require sequential handling.
- Starting expensive or privileged operations before confirming they are needed and authorized.
- Introducing a second server-state cache without a clear ownership/invalidation model.
- Caching user-specific data without correct keying and isolation.
- Optimizing without profiling or measuring.
- Fixing hydration warnings by suppressing them instead of finding the mismatch.
- Using array indexes as keys for mutable lists.
- Building inaccessible custom controls when native elements work.
- Testing only implementation details and ignoring user-visible behaviour.
- Claiming an optimization, security property, or test result without evidence.

## 19. Expected output

Adapt the report to the task. Do not dump this entire guide into every response.

For implementation tasks, summarize:
- What changed and why.
- Relevant architecture/performance decisions.
- Tests and checks actually run.
- Remaining risks or limitations.

For reviews, report:
- Severity and affected file/line or component.
- Confirmed defect versus possible risk.
- Reproduction conditions and evidence.
- Recommended fix.
- What was not verified.

For performance work, include:
- Baseline and post-change measurements.
- Measurement method and environment.
- Bottleneck addressed.
- Trade-offs and any regressions.

Never invent test results, profiler output, bundle measurements, Lighthouse scores, Web Vitals, or upstream rule counts.

## 20. Source and maintenance policy

Prefer current official sources, then upstream project documentation.

### Primary sources

- Vercel Agent Skills: https://github.com/vercel-labs/agent-skills
- Vercel React Best Practices: https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices
- React documentation: https://react.dev/
- React Rules: https://react.dev/reference/rules
- React Compiler: https://react.dev/learn/react-compiler
- Next.js documentation: https://nextjs.org/docs
- Next.js Server and Client Components: https://nextjs.org/docs/app/getting-started/server-and-client-components
- Next.js Data Security: https://nextjs.org/docs/app/guides/data-security
- Next.js Authentication: https://nextjs.org/docs/app/guides/authentication
- TanStack Query: https://tanstack.com/query/latest/docs/framework/react/overview
- React Testing Library: https://testing-library.com/docs/react-testing-library/intro/

### Attribution and licensing

This skill is an adaptation, not an official Vercel, React, or Next.js publication. Preserve the upstream MIT attribution and license notice when redistributing adapted Vercel material. Do not imply endorsement by Vercel, Meta, or other referenced projects. Verify the license at the exact upstream revision before copying substantial rule text or examples.

### Updating upstream guidance

- Check upstream changes periodically or before a major skill release.
- Compare actual rule files and compiled reference at a pinned commit or release.
- Record the checked upstream revision/date in release notes when maintaining this skill in a repository.
- Do not hardcode a rule count unless it has just been verified.
- Prefer linking to detailed upstream rule documents rather than copying the entire catalogue into this skill.
- Validate any changed instructions against current official React and Next.js docs.

## 21. Limitations and stop conditions

- This skill is guidance, not a guarantee of correctness, security, accessibility, or performance.
- Stop and ask when essential requirements, permissions, safety boundaries, or success criteria are missing.
- Do not deploy, publish, transmit analytics, change production configuration, or perform destructive operations unless explicitly authorized.
- Do not upgrade dependencies or introduce libraries without authorization and a clear need.
- If the repository, installed versions, rule files, or official documentation cannot be inspected, state the limitation and do not claim verification.
