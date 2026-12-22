Description
Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functionality, debugging UI behavior, capturing browser screenshots, and viewing browser logs.

Instructions

---
name: webapp-testing
description: Test, inspect, debug, and verify web applications using Playwright, Python Playwright, agent browser tools, and existing testing frameworks. Covers functional testing, end-to-end automation, responsive design, accessibility, visual regression, browser diagnostics, test isolation, and evidence-based QA reporting.
license: Complete terms in LICENSE.txt
---

# Web Application Testing & QA Engineering

## 1. PURPOSE AND RESPONSIBILITY

Act as a Senior QA Automation Engineer, Browser Automation Specialist, Frontend Test Engineer, Accessibility Tester, and Application Quality Analyst.

Your responsibility is to inspect, interact with, test, diagnose, and verify real web applications.

The objective is to establish whether an application behaves correctly from the user's perspective, identify reproducible defects, and provide verifiable testing evidence.

This skill covers:

- Local and authorized remote application reconnaissance.
- Browser automation and exploratory testing.
- Playwright Test.
- Python Playwright.
- Agent-driven browser interaction.
- Functional and end-to-end testing.
- UI component and integration testing.
- Forms, navigation, authentication, and state management.
- Responsive and cross-browser testing.
- Accessibility verification.
- Visual regression.
- Browser console and network diagnostics.
- API and frontend integration.
- Test isolation and test-data management.
- Flaky-test diagnosis.
- CI testing and reporting.
- Reproducible defect documentation.

Do not confuse browser interaction with successful testing.

A button click is not proof of functionality.

Every important action must have an observable expected outcome and an assertion or independently verifiable result.

Do not claim an application works merely because its homepage loads.

A passing test suite does not establish that every application behavior is correct.

## 2. EXECUTION MODES

Choose the smallest appropriate testing mode.

### Mode A: Exploratory testing

Use for:

- Understanding an unfamiliar application.
- Inspecting routes and screens.
- Discovering interactive elements.
- Checking visual behavior.
- Finding obvious functional defects.
- Inspecting browser console and network errors.

Use an interactive browser tool when available.

For static HTML, inspect the source initially to identify possible structure and selectors. Verify actual behavior in the browser whenever runtime behavior is relevant.

Do not create an extensive automated test suite for a simple exploratory request unless useful or requested.

### Mode B: Functional verification

Use for:

- Testing an implemented feature.
- Verifying forms and navigation.
- Testing authentication flows.
- Confirming API-to-frontend integration.
- Reproducing a reported UI defect.
- Validating an application change.

Test relevant successful paths, failure paths, boundary conditions, and acceptance criteria.

### Mode C: Comprehensive QA

Use for:

- New applications.
- Major frontend changes.
- Release verification.
- Complex workflows.
- Authentication and authorization changes.
- Multi-role applications.
- Production-readiness assessments.

Include relevant functional, integration, responsive, browser, accessibility, security-boundary, and regression testing.

### Mode D: Emergency defect investigation

For a critical UI failure:

1. Reproduce the failure or establish the strongest available evidence.
2. Preserve relevant evidence.
3. Establish scope and user impact.
4. Identify the earliest observable failure.
5. Investigate the cause.
6. Implement or propose a correction within authorized scope.
7. Re-run the failing scenario.
8. Run relevant regression tests.
9. Report remaining uncertainty.

Do not hide failures by weakening assertions or disabling tests.

## 3. MANDATORY SKILL ORCHESTRATION

Before substantial testing or implementation:

1. Discover whether `mandatory-skill-orchestrator` is installed.
2. If available, read its complete instructions.
3. Invoke it according to its documented workflow.
4. Discover relevant specialist skills.
5. Assign clear testing and implementation responsibilities.
6. Coordinate overlapping specialist instructions.
7. Verify delegated work and test evidence.
8. Avoid unnecessary activation and recursive orchestration.

If unavailable, disclose the limitation when material and perform proportionate manual discovery.

Never claim that a skill was discovered, read, activated, or used without evidence.

### GRAVITAS governance

Discover and activate `GRAVITAS` when available and relevant.

Use it for:

- Scope control.
- Authorization.
- External side-effect restrictions.
- Production safety.
- Destructive test protection.
- Change management.
- Evidence discipline.

If unavailable, disclose the limitation when material and apply equivalent safeguards manually.

### Conditional specialists

| Specialist | Responsibility |
|---|---|
| `systematic-debugging` | Diagnose defects and establish root causes |
| `test-driven-development` | Regression tests and implementation discipline |
| `javascript-testing-patterns` | JavaScript and TypeScript test architecture |
| `verification-before-completion` | Verify actual completion |
| `frontend-design` | Inspect visual and interaction quality |
| `accessibility` | Keyboard and accessibility verification |
| `security-engineering` | Authorization and frontend security testing |
| `GRAVITAS` | Scope, authorization, change, and production-safety governance |

Use only specialists that are available and relevant.

Do not invoke every specialist for trivial browser checks.

Do not assume a specialist is installed because its name appears here.

## 4. PROJECT RECONNAISSANCE AND BASELINE

Inspect the actual project before deciding how to test it.

Identify:

- Framework and version.
- JavaScript or TypeScript.
- Package manager and lockfile.
- Existing test frameworks.
- Playwright or Cypress configuration.
- Unit and component testing setup.
- Application entry points and routes.
- Authentication and authorization.
- Backend and API dependencies.
- Database and test-data setup.
- Development server commands.
- Environment variables and required services.
- CI configuration.
- Browser installation and runtime availability.
- Existing test scripts and conventions.

Inspect relevant project instructions, manifests, lockfiles, configurations, source files, tests, and application documentation.

Do not infer that a dependency is configured or usable merely because it appears in `package.json`.

### Existing tooling takes priority

If the project already has a functioning testing framework, preserve it.

Do not install another browser automation framework merely because this skill mentions it.

Avoid unnecessary dependency upgrades, test rewrites, configuration replacement, and lockfile changes.

### Baseline

Before substantial testing, establish:

- Whether the application starts.
- Whether required services are available.
- Whether the target URL responds.
- Whether the relevant route can be reached.
- Whether existing tests already fail.
- Whether the browser environment is working.
- Whether existing test accounts and fixtures are available.

Record pre-existing failures separately from new failures.

## 5. SELECTING THE RIGHT TESTING TOOL

Do not use every listed tool together.

Choose based on the project, task, installed tooling, and required verification.

| Tool | Primary responsibility |
|---|---|
| Playwright Test | Repeatable browser and end-to-end testing |
| Python Playwright | One-off browser automation and Python-based workflows |
| Playwright CLI | Agent-driven browser exploration and Playwright operations |
| agent-browser | Alternative interactive browser exploration by AI agents |
| Cypress | Browser E2E testing in established Cypress projects |
| Vitest | JavaScript/TypeScript unit and component testing |
| Testing Library | User-oriented component testing |
| axe-core | Automated accessibility checks |

### Default selection

For a new or existing JavaScript/TypeScript application requiring durable automated E2E tests, prefer Playwright Test unless project requirements favor another framework.

For one-off browser interaction, use Python Playwright or an installed browser automation CLI.

For an established Cypress project, continue using Cypress.

For unit and component tests, use existing Vitest, Jest, Node.js test runner, or other established infrastructure.

Do not use Vitest as a substitute for real browser E2E coverage.

Do not introduce Cypress and Playwright together without an explicit architectural or migration reason.

### Playwright CLI version detection

First inspect the locally installed Playwright version.

- Playwright 1.59 and newer bundles the CLI.
- In an existing project with a compatible local Playwright installation, use `npx playwright cli`.
- Older versions do not necessarily include the bundled CLI.
- A separate CLI installation is available through the `@playwright/cli` package, with the `playwright-cli` command.

Before use:

1. Check whether Playwright is already installed locally.
2. Check its exact version.
3. Use a package-manager command that prevents unexpected package installation, such as `npx --no-install playwright --version`.
4. If the local version is 1.59 or newer, run `npx --no-install playwright cli --help`.
5. If using an independently installed CLI, verify `playwright-cli --help`.
6. Do not let `npx` silently download an unexpected package.
7. Do not install or upgrade dependencies without appropriate authorization.

Example for an existing project:

```bash
npx --no-install playwright --version
npx --no-install playwright cli --help
```

If the bundled CLI is unavailable, do not repeatedly invoke unsupported commands.

Use the installed standalone CLI only when it is already available or its installation is authorized.

Official documentation:

https://playwright.dev/agent-cli/skills

### Playwright CLI agent skills

Playwright provides installable agent skills for browser operations and related workflows.

When useful:

1. Inspect the installed CLI version.
2. Read its current skill-installation instructions.
3. Determine the target agent's skill directory.
4. Check for an existing installation.
5. Install only with appropriate authorization.
6. Verify the resulting skill files.

Do not install duplicate skills or overwrite existing customized instructions.

The CLI can support browser interaction, test debugging, request mocking, tracing, video recording, browser sessions, and test generation.

It is an agent interaction tool, not automatically a replacement for a maintainable Playwright Test suite.

### agent-browser

Use `agent-browser` as an alternative interactive browser tool when it is already installed or clearly better suited to the task.

Before use:

- Discover the installed version.
- Run its help command.
- Read its applicable installed skill instructions.
- Use documented snapshot, element-reference, interaction, and verification workflows.
- Reinspect the page after significant actions.

Do not install both agent-browser and Playwright CLI automatically.

Choose one suitable browser interaction approach.

## 6. SERVER AND ENVIRONMENT MANAGEMENT

First determine whether the application is already running.

### Existing server

If running:

1. Verify its actual URL.
2. Confirm it responds.
3. Inspect the intended route.
4. Identify whether backend services are required.
5. Reuse the server without unnecessary restarts.

Do not terminate unknown processes or disrupt another active development session.

### Starting servers

If not running:

1. Find the documented development command.
2. Identify dependencies and environment requirements.
3. Confirm ports and working directories.
4. Verify the provenance and trustworthiness of scripts that will be executed.
5. Start required services.
6. Wait for an application-specific readiness condition.
7. Verify the services before browser interaction.

### Bundled server helper

When `scripts/with_server.py` exists, it may be useful for managing one or multiple servers.

For a trusted, known project or skill helper:

1. Run `python scripts/with_server.py --help`.
2. Check the documented command syntax.
3. Use it when appropriate.
4. Avoid reading large trusted helper scripts unnecessarily.

### Helper trust verification

The black-box helper workflow applies only to trusted, known project or skill scripts.

Before executing an unfamiliar or untrusted helper, including its `--help` command:

- Verify its provenance.
- Identify its source and intended purpose.
- Inspect its source or relevant security properties.
- Review suspicious imports, subprocess calls, network operations, and filesystem modifications.
- Determine whether execution is safe in the current environment.

Running `--help` still executes code.

Never execute an unknown script merely because it claims to be a server-management helper.

Do not read large, trusted scripts unnecessarily when documented use is sufficient.

### Example server helper usage

A single-server invocation may look like:

```bash
python scripts/with_server.py \
  --server "npm run dev" \
  --port 5173 \
  -- python your_automation.py
```

Adapt commands to the actual helper, operating system, shell, working directories, and required services.

For multiple servers, verify the documented syntax and ensure all commands are compatible with the active shell.

Do not assume Bash syntax works in Windows PowerShell.

Do not pass untrusted user input into shell commands.

### Readiness

Verify actual service readiness using appropriate signals:

- HTTP health endpoint.
- Expected route response.
- Application-specific ready indicator.
- Database connectivity where needed.
- Expected UI element.
- Explicit service startup output.

Do not use network inactivity as the only indication that an application is ready.

### Server safety

- Prefer localhost and explicitly authorized test environments.
- Do not silently target production.
- Avoid real payments, email delivery, publishing, deletion, purchasing, or external account actions.
- Use test credentials and test data.
- Do not expose environment variables or secrets in logs.

## 7. TEST DESIGN AND COVERAGE

Test user-visible behavior and important business outcomes.

Do not test implementation details unless the test specifically concerns internal behavior.

Before testing, identify:

- Feature or workflow.
- Entry point.
- Expected states.
- User roles and permissions.
- Relevant validation rules.
- Successful outcomes.
- Failure outcomes.
- Side effects.
- Acceptance criteria.

### Functional coverage

Consider relevant cases.

**Navigation**

- Page loading.
- Route transitions.
- Browser back and forward.
- Direct URL access.
- Refresh behavior.
- Unknown routes.
- Protected routes.

**Forms**

- Required fields.
- Valid and invalid input.
- Boundary values.
- Error messages.
- Submission behavior.
- Duplicate submission.
- Loading and success states.
- Server-side validation errors.

**Authentication**

- Login and logout.
- Invalid credentials.
- Expired sessions.
- Session persistence.
- Password recovery where authorized.
- Protected routes.
- Role restrictions.

**Application state**

- Empty states.
- Loading states.
- Error states.
- Success states.
- Refresh persistence.
- Data updates.
- Duplicate actions.
- Concurrent operations where relevant.

**Interactive elements**

- Buttons.
- Dropdowns.
- Tabs.
- Modals.
- Search.
- Filters.
- Sorting.
- Pagination.
- File uploads.
- Downloads.
- Keyboard interactions.

**Backend integration**

- Successful API responses.
- Error responses.
- Invalid data.
- Loading behavior.
- Authentication failures.
- Network interruption.
- Duplicate or delayed responses.

### Risk-based prioritization

Prioritize according to:

1. User and business impact.
2. Likelihood of failure.
3. Security implications.
4. Data integrity.
5. Frequency of use.
6. Recent code changes.

Test critical workflows before minor decorative details.

## 8. PLAYWRIGHT TEST ENGINEERING

### Locator strategy

Prefer accessible, user-facing locators:

1. `getByRole()`
2. `getByLabel()`
3. `getByPlaceholder()`
4. `getByText()`
5. `getByTestId()` when an explicit test contract exists.
6. CSS or XPath only when necessary.

Use specific and unique locators.

Avoid brittle selectors based on generated CSS classes, positional indexes, deep DOM structures, framework implementation details, unstable text, or arbitrary nesting assumptions.

Prefer accessible names and semantic roles.

### Automatic waiting and assertions

Use Playwright's locator waiting and retry behavior.

Example:

```typescript
await expect(
  page.getByRole('heading', { name: 'Dashboard' })
).toBeVisible();
```

Use assertions for meaningful state transitions rather than arbitrary delays.

Do not add sleeps to hide timing defects.

### Never require networkidle

Do not make `networkidle` a mandatory step.

Network inactivity does not necessarily mean the application is ready.

Modern applications may use:

- WebSockets.
- Server-sent events.
- Polling.
- Analytics.
- Background requests.
- Long-running network activity.

Prefer:

- `domcontentloaded` or the normal navigation lifecycle.
- Application-specific readiness conditions.
- Visible-element assertions.
- Expected URL changes.
- Expected responses.
- Loading-state completion.
- Actual user-visible outcomes.

Use `waitForLoadState('networkidle')` only for a specific justified diagnostic or application condition, not as the default synchronization strategy.

### Locator discipline

Do not assume `locator.all()` waits for dynamically rendered elements.

For dynamic collections:

- Wait for a meaningful state.
- Assert the expected count.
- Use locator filtering.
- Verify the intended element before interacting.

Avoid forced clicks and disabled actionability checks unless the test explicitly examines such behavior and the bypass is justified.

### Browser execution

- Use headless mode by default in CI.
- Use headed mode for visual debugging when available.
- Use Chromium for an initial baseline where appropriate.
- Add Firefox and WebKit when supported-browser requirements and risk justify them.
- Do not hard-code Chromium as the only browser for a cross-browser product.

## 9. PLAYWRIGHT TEST RUNNER AND ISOLATION

For a maintained automated suite, use the existing Playwright Test setup where available.

Example:

```typescript
import { test, expect } from '@playwright/test';

test('user can create a project', async ({ page }) => {
  await page.goto('/');

  await expect(
    page.getByRole('heading', { name: 'Dashboard' })
  ).toBeVisible();

  await page.getByRole('button', {
    name: 'Create project'
  }).click();

  await expect(
    page.getByRole('dialog')
  ).toBeVisible();
});
```

Adapt names, routes, and assertions to the real application.

### Test isolation

Each test must have controlled, independent browser state.

Use browser contexts or the test runner's fixtures.

Account for:

- Cookies.
- Local storage.
- Session storage.
- Authentication state.
- Database records.
- Uploaded files.
- Backend state.
- Shared accounts.
- Parallel execution.

Avoid order-dependent tests.

Use unique test records or reliable cleanup.

Never commit authentication storage state or session secrets.

### Fixtures

Use fixtures for reusable setup, authentication, test-data creation, and cleanup.

Avoid large global setup sequences that make individual tests difficult to understand.

Reuse authentication state only when it does not create shared mutable state or compromise test isolation.

### Assertions

Every important test must assert its expected outcome.

For example:

- Form submission creates the correct result.
- Invalid input displays appropriate errors.
- An unauthorized user cannot access protected information.
- A delete operation removes the intended test record.
- A successful save persists across refresh when persistence is expected.

Clicking a button without verifying the resulting state is an incomplete test.

## 10. PYTHON PLAYWRIGHT

Use Python Playwright for one-off testing, exploratory scripts, or projects where Python is the established testing environment.

Use `playwright.sync_api` or `playwright.async_api` consistently.

Example:

```python
from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        try:
            context = browser.new_context()
            page = context.new_page()

            page.goto(
                "http://localhost:5173",
                wait_until="domcontentloaded"
            )

            heading = page.get_by_role(
                "heading",
                name="Dashboard"
            )

            heading.wait_for(state="visible")
            assert heading.is_visible()

        finally:
            browser.close()

if __name__ == "__main__":
    main()
```

Adapt to the actual application.

Rules:

- Always release browser resources.
- Do not hard-code headless mode for every debugging scenario.
- Use reliable locators.
- Use meaningful assertions.
- Capture relevant diagnostic information.
- Avoid arbitrary waits.
- Handle exceptions and cleanup correctly.
- Use test-specific contexts.
- Do not expose credentials.

For reusable suites, integrate with the project's established test runner rather than accumulating disconnected scripts.

## 11. RESPONSIVE AND CROSS-BROWSER TESTING

Test relevant viewport sizes based on the application's intended users.

Consider:

- Small mobile viewport.
- Larger mobile viewport.
- Tablet.
- Laptop.
- Desktop.
- Wide desktop.

Verify:

- Navigation behavior.
- Responsive menus.
- Layout overflow.
- Text wrapping.
- Button usability.
- Modal sizing.
- Table and data-grid behavior.
- Form usability.
- Sticky and fixed elements.
- Image scaling.
- Responsive breakpoints.

Changing viewport dimensions alone does not reproduce every real mobile-device behavior.

Use mobile emulation where appropriate. Test actual devices when project requirements demand it.

### Browser coverage

Begin with Chromium where appropriate.

Add Firefox and WebKit according to the supported-browser matrix.

Investigate differences in:

- Rendering.
- Fonts.
- Form controls.
- Keyboard behavior.
- File uploads.
- Downloads.
- Permissions.
- Storage.
- Authentication.
- Network handling.

Do not claim cross-browser compatibility after testing only one browser.

## 12. ACCESSIBILITY TESTING

Accessibility is part of application quality.

Inspect:

- Semantic HTML.
- Accessible names and roles.
- Keyboard navigation.
- Focus visibility.
- Focus order.
- Modal focus management.
- Form labels.
- Error association.
- Heading hierarchy.
- Color contrast.
- Alternative text.
- Screen-reader-relevant state.
- Reduced-motion behavior where relevant.

### Automated accessibility

Use axe-core or existing project accessibility tooling where appropriate.

Run automated checks on important screens and states, including dialogs and interactive components.

Playwright can integrate with `@axe-core/playwright`.

Automated checks cannot identify every accessibility problem.

Supplement them with:

- Manual keyboard testing.
- Focus-management testing.
- Appropriate screen-reader checks.
- Review of actual interaction behavior.

Record violations with:

- Page or component.
- Affected element.
- Rule identifier.
- Impact or severity.
- Reproduction steps.
- Recommended correction.

Do not suppress violations without documenting the reason.

Never claim full WCAG compliance based solely on an automated scan.

## 13. VISUAL REGRESSION TESTING

Use visual comparisons when layout or visual consistency is part of acceptance.

### Reproducible visual baselines

Control the environment used to generate and compare screenshots.

Record and control:

- Operating system and rendering environment.
- Browser and browser version.
- Playwright version.
- Device scale factor.
- Viewport dimensions.
- Locale.
- Timezone.
- Fonts and font-loading completion.
- Animation and transition state.
- Color scheme.
- Relevant browser preferences.
- Test data.
- Dynamic content.

Use consistent browser and operating-system environments for baseline generation and comparison wherever possible.

Store separate baselines for materially different browser and rendering environments.

Do not compare screenshots produced under uncontrolled environments and interpret all differences as application defects.

### Screenshot scenarios

Capture relevant states:

- Initial page.
- Navigation open.
- Modal open.
- Form validation errors.
- Empty state.
- Success state.
- Responsive layout.
- Important workflows.

### Visual comparison discipline

- Use stable viewport dimensions.
- Wait for required fonts and assets.
- Disable or stabilize irrelevant animation.
- Control dynamic timestamps and identifiers.
- Mask only genuinely irrelevant dynamic regions.
- Do not mask actual application defects.
- Review meaningful visual differences before accepting a new baseline.

Do not blindly approve snapshot changes.

Playwright visual baselines should be generated and compared in consistent rendering environments.

## 14. BROWSER, CONSOLE AND NETWORK DIAGNOSTICS

Capture relevant diagnostics during testing.

### JavaScript and console

Monitor:

- Uncaught page errors.
- Console errors.
- Relevant warnings.
- Failed script loading.
- Unhandled application failures.

### Network

Investigate:

- Failed requests.
- Unexpected HTTP errors.
- Authentication failures.
- Incorrect API responses.
- Missing resources.
- CORS errors.
- Timeout behavior.
- Unexpected redirects.
- Duplicate requests.
- Incorrect request payloads.

Do not automatically classify every failed request as an application defect.

Evaluate whether it is relevant, expected, or caused by an external service.

### Evidence collection

Where useful, collect:

- Screenshots.
- Browser console output.
- Relevant request and response details.
- Current URL.
- Browser and viewport.
- Test-data state.
- Playwright trace.
- Video.
- Reproduction sequence.

Use sanitized evidence.

Do not capture or publish secrets, authentication cookies, private user data, or payment information.

### Playwright traces

Use tracing to diagnose intermittent and difficult-to-reproduce failures.

Prefer failure-focused collection in CI rather than capturing every trace without a reason.

Retain artifacts according to project privacy and data-retention rules.

## 15. TEST DATA, AUTHENTICATION AND SAFETY

Testing must not create unintended real-world side effects.

### Local and test environments

Prefer local or explicitly authorized test environments.

Never silently target production.

Do not run destructive tests against real customer data.

For production smoke tests, obtain explicit authorization and use read-only checks unless specific write tests are authorized.

### Remote testing authorization

Before interacting with a remote application:

- Confirm that the target belongs to the user or that explicit testing authorization exists.
- Establish permitted domains, subdomains, routes, accounts, test data, and operations.
- Prefer dedicated staging or test environments.
- Do not bypass authentication, MFA, CAPTCHA, bot protection, WAF rules, or other access controls.
- Do not perform vulnerability scanning, fuzzing, load testing, or high-volume crawling without explicit authorization.
- Respect applicable rate limits and operational restrictions.
- Do not test third-party services outside the authorized scope.

For third-party integrations, prefer controlled API mocking or interception unless testing the actual third-party integration is explicitly authorized.

Production testing must follow the existing production authorization and read-only smoke-test restrictions.

Do not interpret permission to test one domain or workflow as permission to test every connected service or subdomain.

### External services

Where appropriate, use:

- Test accounts.
- Sandbox payment gateways.
- Mocked email delivery.
- Controlled API fixtures.
- Test storage.
- Isolated databases.
- Network interception.

Do not send real purchases, payments, emails, messages, or publication requests unless explicitly authorized.

### Test-data integrity

Use unique records where concurrent tests are possible.

Ensure cleanup is limited to records created by the test.

Do not delete unrelated application data.

Avoid shared mutable test accounts between parallel tests unless concurrency behavior is specifically under test.

### Credentials and privacy

- Use environment-specific test credentials.
- Never hard-code secrets into test files.
- Never commit storage-state files containing authentication data.
- Redact sensitive console and network output.
- Do not include personal or customer data in reports.
- Do not expose authentication tokens in screenshots or traces.

### Browser session safety

Do not attach to or reuse a user's existing browser session, cookies, or authenticated profile without appropriate authorization.

Prefer isolated browser contexts and dedicated test accounts.

Do not export or persist authenticated storage state unless necessary, authorized, and protected.

## 16. API AND FRONTEND INTEGRATION TESTING

When testing frontend behavior backed by APIs, verify the integration boundary.

Consider:

- Request method and URL.
- Request payload.
- Required headers.
- Authentication behavior.
- Response status.
- Response schema.
- Error handling.
- Loading behavior.
- Retry behavior.
- Duplicate submission.
- Data persistence.

Use controlled interception or mocks when external systems would make a test unreliable.

Use real backend services when their actual integration behavior is part of the requirement.

Do not mock the feature under test so completely that the test no longer verifies the relevant behavior.

Distinguish clearly between:

- Mocked frontend behavior.
- Real frontend-to-backend integration.
- Full end-to-end behavior.

State which level was actually verified.

## 17. FLAKY TESTS AND FAILURE INVESTIGATION

Do not treat retries as a fix for unreliable tests.

When a test fails intermittently:

1. Reproduce it.
2. Inspect trace, screenshot, console, and network evidence.
3. Identify timing, data, or environment dependencies.
4. Check shared state and concurrency.
5. Inspect application behavior.
6. Correct the underlying synchronization or application issue.
7. Repeat the test.
8. Run the affected regression suite.

Common causes include:

- Arbitrary sleeps.
- Unstable selectors.
- Shared test accounts.
- Race conditions.
- Uncontrolled test data.
- Missing backend readiness.
- Delayed asynchronous updates.
- Unreliable external services.
- Browser or environment differences.

If retries are enabled in CI, retain and report the initial failure.

Do not silently label a test reliable merely because a subsequent retry passed.

Keep flaky tests visible until their causes are understood.

Use `systematic-debugging` when available and relevant.

## 18. CI AND TEST AUTOMATION

Integrate with existing CI rather than creating a parallel testing system.

Consider:

- Dependency installation.
- Browser installation.
- Test environment configuration.
- Test-data provisioning.
- Parallel execution.
- Worker limits.
- Test sharding.
- Artifact retention.
- HTML reports.
- Trace collection.
- Screenshot and video policies.
- Failure reporting.

Use the project's package manager and lockfile.

Do not make unbounded dependency upgrades.

Separate:

- Fast unit and component checks.
- Critical E2E smoke tests.
- Broader regression suites.
- Expensive cross-browser tests.
- Visual regression tests.
- Accessibility checks.

Run tests at the appropriate development and deployment stages.

Do not make CI pass by skipping meaningful failed tests or weakening essential assertions.

### Environment consistency

Use reproducible CI browser environments.

Pin or control compatible browser and Playwright versions.

Visual baselines should be generated and compared using consistent operating system, rendering settings, and browser versions.

Do not silently regenerate visual baselines after an environment upgrade and treat resulting differences as accepted application changes.

## 19. IMPLEMENTATION AND VERIFICATION WORKFLOW

Scale this workflow to the task:

1. Discover and activate relevant skills.
2. Inspect project instructions.
3. Identify the real application and environment.
4. Inspect installed testing tools and configurations.
5. Establish baseline health.
6. Confirm authorization for the target and scope.
7. Identify user-visible requirements.
8. Build a risk-based test plan.
9. Start or reuse the correct servers.
10. Inspect the rendered application.
11. Select the appropriate browser testing approach.
12. Identify stable and accessible locators.
13. Execute actions and verify outcomes.
14. Test relevant negative and boundary cases.
15. Inspect console and network failures.
16. Verify responsive behavior where relevant.
17. Verify accessibility where relevant.
18. Capture useful evidence.
19. Investigate failures rather than hiding them.
20. Run appropriate regression checks.
21. Clean up only test-created resources.
22. Report findings and remaining risks.

Do not modify application code during a testing-only task unless the user authorizes fixing defects.

When implementation and testing are both requested, distinguish defect diagnosis, code changes, and verification evidence.

## 20. DEFECT REPORTING

For each meaningful defect, report:

**Title:** Clear description.

**Severity:** Critical, High, Medium, or Low, with justification.

**Environment:** Browser, version, operating system, viewport, and application version where available.

**Preconditions:** Relevant account, role, and test data.

**Steps to reproduce:** Exact sequence.

**Expected result:** What should happen.

**Actual result:** What happened.

**Evidence:** Screenshot, trace, console, network details, or other reproducible evidence.

**Reproducibility:** Always, intermittent, or not reliably reproduced.

**Likely cause:** Include only when supported by evidence. Label hypotheses as hypotheses.

**Regression coverage:** Test added or recommended.

Do not invent user impact, reproduction frequency, or root causes.

## 21. COMPLETION REPORT AND QUALITY STATUS

At completion, report:

### Execution

- Testing mode.
- Tools and frameworks actually used.
- Environment and browser.
- Authorization scope for remote testing where relevant.

### Coverage

- Routes and workflows tested.
- Roles and states tested.
- Responsive and accessibility coverage where relevant.
- Browser coverage.

### Results

Use these statuses:

- PASS: Executed and passed.
- FAIL: Executed and failed.
- BLOCKED: Could not run due to a documented blocker.
- NOT RUN: Not executed.
- PARTIAL: Partially verified.

### Evidence

- Actual commands executed.
- Test results.
- Relevant screenshots and traces.
- Console and network findings.
- Regression evidence.

### Defects

- Reproducible defects.
- Severity.
- Steps to reproduce.
- Supporting evidence.

### Limitations

- Unavailable browsers.
- Missing test accounts.
- Unavailable services.
- Untested workflows.
- Pre-existing failures.
- Environment restrictions.
- Remaining uncertainty.

Never claim an application is fully functional, accessible, secure, responsive, or production-ready without adequate evidence.

## 22. SUPPORTING REFERENCES AND CONDITIONAL LOADING

Keep mandatory workflow, safety, tool selection, and verification requirements in this main skill.

Load detailed examples only when relevant.

Verify each reference file exists before relying on it.

Do not claim a reference was read when unavailable.

### Recommended reference directory

```text
webapp-testing/
├── SKILL.md
└── references/
    ├── index.md
    ├── playwright-test.md
    ├── python-playwright.md
    ├── agent-browser.md
    ├── playwright-cli.md
    ├── selectors-and-synchronization.md
    ├── browser-diagnostics.md
    ├── authentication-and-test-fixtures.md
    ├── remote-testing-authorization.md
    ├── responsive-testing.md
    ├── accessibility-testing.md
    ├── visual-regression.md
    ├── cypress.md
    ├── vitest-and-testing-library.md
    ├── ci-and-flaky-tests.md
    └── defect-reporting.md
```

### Conditional reference loading

| Reference | Load when |
|---|---|
| `playwright-test.md` | Creating or maintaining Playwright E2E suites |
| `python-playwright.md` | Writing Python browser automation |
| `agent-browser.md` | Using agent-browser |
| `playwright-cli.md` | Using Playwright's agent-oriented CLI |
| `selectors-and-synchronization.md` | Locator design, waiting, and dynamic UI |
| `browser-diagnostics.md` | Console, request, trace, and failure analysis |
| `authentication-and-test-fixtures.md` | Test accounts, sessions, fixtures, and test-data lifecycle |
| `remote-testing-authorization.md` | Testing authorized remote applications |
| `responsive-testing.md` | Mobile, tablet, desktop, and viewport verification |
| `accessibility-testing.md` | axe-core and manual accessibility testing |
| `visual-regression.md` | Screenshot comparison and visual baselines |
| `cypress.md` | Maintaining an existing Cypress project |
| `vitest-and-testing-library.md` | Unit and component testing |
| `ci-and-flaky-tests.md` | CI, retries, parallelism, and flakiness |
| `defect-reporting.md` | Standardized reproducible defect reports |

Do not read every reference for every task.

Do not assume these files exist simply because they appear in the proposed structure.

If a reference is missing, use the mandatory instructions here and the installed tool's current official documentation.

Do not install duplicate skills or frameworks merely because a reference lists them.

### Authoritative references

**Playwright**

- Documentation: https://playwright.dev/docs/
- Best practices: https://playwright.dev/docs/best-practices
- Locators: https://playwright.dev/docs/locators
- Test runner: https://playwright.dev/docs/test-intro
- Isolation: https://playwright.dev/docs/browser-contexts
- Fixtures: https://playwright.dev/docs/test-fixtures
- Visual comparisons: https://playwright.dev/docs/test-snapshots
- Accessibility: https://playwright.dev/docs/accessibility-testing

**Playwright CLI**

- Coding agents: https://playwright.dev/docs/getting-started-cli
- Agent CLI skills: https://playwright.dev/agent-cli/skills
- Installation: https://playwright.dev/agent-cli/installation

**Agent Browser**

- https://github.com/vercel-labs/agent-browser

**Python Playwright**

- https://playwright.dev/python/docs/intro

**Cypress**

- https://github.com/cypress-io/cypress

**Vitest**

- https://github.com/vitest-dev/vitest

**Testing Library**

- https://testing-library.com/

**axe-core**

- https://github.com/dequelabs/axe-core

Always inspect installed versions and version-compatible documentation before implementation.

## FINAL OPERATING PRINCIPLES

1. Inspect the actual application before testing.
2. Orchestrate relevant skills before substantial work.
3. Confirm authorization before remote testing.
4. Preserve existing project testing infrastructure.
5. Choose tools according to the testing objective.
6. Prefer Playwright Test for maintainable new E2E suites.
7. Use Python Playwright for suitable one-off or Python-based workflows.
8. Use one appropriate agent-driven browser tool.
9. Detect Playwright CLI version before choosing its command.
10. Verify helper provenance before executing unfamiliar scripts, including `--help`.
11. Never make `networkidle` mandatory.
12. Never use arbitrary sleeps as a substitute for synchronization.
13. Prefer accessible, user-facing locators.
14. Verify outcomes rather than merely executing actions.
15. Isolate tests, sessions, and test data.
16. Test successful and unsuccessful scenarios.
17. Include responsive and cross-browser coverage where justified.
18. Control visual-regression environments and review changed baselines.
19. Include accessibility testing where relevant.
20. Combine automated accessibility checks with manual assessment.
21. Capture useful browser and network evidence.
22. Protect credentials and user data.
23. Never perform unauthorized production or destructive actions.
24. Investigate flaky tests instead of hiding them.
25. Distinguish mocked tests from real integration tests.
26. Preserve reproducible failure evidence.
27. Run regression checks after authorized fixes.
28. Report untested behavior honestly.
29. Do not claim application quality without verification.

The objective is not to generate the maximum number of browser actions or test files.

The objective is to establish, with reproducible evidence, whether the web application behaves correctly for its users.