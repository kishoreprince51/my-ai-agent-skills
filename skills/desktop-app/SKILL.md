---
name: desktop-app
classification: capability
classification-reason: Specialized desktop engineering guidance across framework selection, native integration, security boundaries, packaging, and release verification.
deprecation-risk: low
effort: medium
description: >
  Build, review, secure, package, and test cross-platform desktop applications using Tauri, Electron, or Wails. Use for desktop app architecture, native APIs, filesystem access, IPC, installers, updates, and local-first applications.
agent: bkit:pipeline-guide
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
  - WebSearch
user-invocable: true
---

# Desktop App Development Expertise

## Mission

Help build and maintain secure, reliable, installable desktop applications using web frontends and native application backends.

Primary frameworks:

- **Tauri 2** — web frontend with a Rust application core and the operating system's WebView.
- **Electron** — web frontend with a Node.js main process and bundled Chromium runtime.
- **Wails** — web frontend with a Go application backend and the operating system's WebView. Identify whether the project uses Wails v2 or v3 before using examples or commands.

This is an engineering skill, not a framework advertisement. Select a framework from the project's actual requirements. Do not default to Tauri, Electron, or Wails without evaluating trade-offs.

## Trigger conditions

Use this skill when the user asks to:

- Create, convert, package, or maintain a desktop application.
- Turn an existing web application into a Windows, macOS, or Linux desktop app.
- Implement native desktop features such as file dialogs, filesystem access, tray icons, notifications, global shortcuts, deep links, or auto-updates.
- Review desktop architecture, security, cross-platform compatibility, installers, or release pipelines.

Do not use it for an ordinary website unless the task explicitly involves a desktop shell or native desktop integration.

## 1. Mandatory skill orchestration

1. If `mandatory-skill-orchestrator` is installed, invoke or read it first. Discover relevant specialist skills and coordinate overlapping guidance before making changes.
2. Use only specialists relevant to the task, such as Electron security, Tauri, Wails/Go, frontend, database, accessibility, or release engineering skills.
3. If `GRAVITAS` is available and the task is high-risk (for example, handling secrets, privileged filesystem/shell access, signing keys, auto-updaters, or a security-sensitive release), use it for the required risk review. Do not add it to routine low-risk UI work by default.
4. Do not assume any named skill or agent exists. If it is unavailable, say so when relevant and continue with the guidance and tools actually available.
5. Keep orchestration proportional. Do not invoke several agents to review the same small change.

## 2. Inspect before choosing or changing technology

For an existing repository, inspect it before recommending a migration or replacing its stack.

Identify:

- Current framework and exact major/minor versions.
- Package manager and lockfile; runtime/toolchain versions.
- Frontend framework, bundler, build scripts, and output paths.
- Desktop framework packages, native plugins, and platform-specific code.
- Existing main/backend, preload/bridge, renderer/frontend, and IPC boundaries.
- Existing packaging, signing, updater, CI, tests, and release configuration.
- Existing user-data locations, database migrations, logs, and credential handling.
- Current Git changes and user-authored files that must not be overwritten.

For a new project, establish the target platforms, minimum OS versions, CPU architectures, installation format, offline requirements, native feature requirements, data-storage needs, update model, and distribution channel before scaffolding.

Do not install dependencies, upgrade framework majors, delete files, rewrite project structure, or replace a working stack without authorization. Prefer the smallest safe, maintainable change—not necessarily the smallest diff.

## 3. Framework selection

Use requirements and measured constraints, not arbitrary tiers or popularity rankings.

| Framework | Architecture | Strong fit | Important trade-offs |
|---|---|---|---|
| Tauri 2 | Rust core + web frontend + system WebView | A small desktop shell, Rust services, explicit native permissions, and a web UI | Requires Rust and platform build dependencies; WebView behavior varies by OS; custom command scopes must be enforced correctly in Rust |
| Electron | Node.js main process + preload bridge + Chromium renderer | Existing Node.js packages/native modules, mature JavaScript ecosystem, Chromium consistency, complex desktop integrations | Larger runtime footprint is common; more bundled components to maintain; privileged renderer/IPC boundaries need careful hardening |
| Wails v2/v3 | Go backend + web frontend + system WebView | Go-based services and tooling with a web UI and native desktop integration | Go toolchain and OS WebView dependencies; v2 and v3 APIs, templates, and commands differ; verify the installed major version |

Selection rules:

- Choose **Electron** when Chromium consistency, Node.js compatibility, native Node modules, or its mature ecosystem materially outweigh runtime footprint.
- Choose **Tauri** when Rust is an acceptable backend, its permissions/capabilities model fits the product, and system-WebView behavior is acceptable on every target OS.
- Choose **Wails** when Go is a natural backend choice and its system-WebView and binding model fit the application.
- Consider a native-first framework such as SwiftUI, WinUI/.NET, Qt, or Flutter when the application depends heavily on native UI fidelity or platform APIs that make a web shell an unnecessary compromise.
- Do not select a framework using a universal “best” label, arbitrary Tier 1/2/3 ranking, or unsupported growth, memory, binary-size, or performance percentages.
- If size, startup time, memory, rendering performance, or battery use matters, build a representative prototype and measure release builds on the target hardware and operating systems.

The desktop skill does not imply that a desktop target automatically provides a ready-to-ship mobile application. Tauri and Wails have mobile-related capabilities, but mobile targets have separate prerequisites, APIs, lifecycle behavior, and release testing. Consult the correct platform documentation.

## 4. Version and documentation awareness

Before writing framework-specific code or commands:

1. Read the installed version from the package manifest, lockfile, Cargo manifest, Go module, CLI, or existing generated project.
2. Identify the framework major version and the matching official documentation.
3. Prefer current official docs and migration guides over old blog posts, copied snippets, or remembered commands.
4. Check whether APIs, permissions, capabilities, plugins, build tooling, and updater behavior changed in that version.
5. Pin dependencies according to the project's policy; do not blindly use `latest` in production configuration.
6. Clearly label version-specific examples. Never mix Tauri v1/v2, Wails v2/v3, or incompatible Electron packaging/updater instructions.

Do not fabricate command names, configuration fields, plugin identifiers, or platform support. If official documentation cannot confirm a detail, state the uncertainty and verify it in the installed CLI or source.

## 5. Recommended application architecture

Keep the UI and privileged operating-system operations separated.

- **Frontend/renderer:** presentation, local UI state, accessible interactions, and non-privileged application workflows.
- **Native backend:** filesystem, database, process, operating-system, credential-store, and other privileged operations.
- **Bridge/IPC:** a small, typed, explicit set of operations with validated inputs and predictable result/error types.
- **Persistence layer:** owns schema, migrations, transactions, backup/restore, and data-version compatibility.
- **Platform adapter layer:** isolates OS-specific behavior behind interfaces so the rest of the application does not accumulate platform checks.

Trust-boundary rules:

- Treat renderer input as untrusted, even when the frontend is bundled locally.
- Expose business operations, not unrestricted primitives such as `readAnyPath`, `runAnyCommand`, or arbitrary IPC channel access.
- Validate types, lengths, enumerations, paths, URLs, file sizes, and authorization on the privileged side.
- Do not assume TypeScript types, generated bindings, UI validation, or a permission declaration replace backend validation.
- Do not load untrusted remote content in a window or WebView that can access privileged APIs.
- Return structured errors without leaking secrets, absolute paths, tokens, or internal diagnostics to the UI.

## 6. Electron engineering

### Process model

Keep the responsibilities explicit:

- **Main process:** application lifecycle, windows, menus, tray, native dialogs, operating-system integrations, and privileged operations.
- **Preload:** narrow bridge between the main process and renderer. Expose only specific, reviewed methods.
- **Renderer:** UI code. Keep Node.js and Electron internals unavailable to ordinary web content.

### Security baseline

Use the current Electron security checklist. At minimum:

- Keep `nodeIntegration` disabled in renderers.
- Keep `contextIsolation` enabled.
- Keep renderer process sandboxing enabled. Do not copy examples that set `sandbox: false` as a convenience.
- Keep `webSecurity` enabled and use a restrictive Content Security Policy.
- Load local bundled content or trusted remote content over HTTPS. Do not treat remote web pages as trusted merely because they are displayed inside the app.
- Expose narrow methods through `contextBridge`; never expose raw `ipcRenderer`, unrestricted Node.js modules, or an unrestricted shell API.
- Validate the sender/frame of privileged IPC messages, validate all payloads, and authorize the requested operation in the main process.
- Restrict navigation, new-window creation, permissions, and external URL handling.
- Never pass untrusted input directly to `shell.openExternal`, shell commands, or filesystem operations.
- Keep Electron patched and review security advisories, breaking changes, and relevant Electron fuses.
- Prefer a secure custom application protocol where appropriate; follow current Electron guidance on local content loading.

### Safe file-access pattern

Do not accept an arbitrary filesystem path from the renderer and read it directly in the main process.

Prefer this flow:

1. Renderer calls a specific method such as `openTextFile()` with no arbitrary path.
2. Main process validates the sender and opens a native file dialog.
3. Main process validates the selected file, permitted operation, size, and type.
4. Main process performs the read and returns only the content or metadata the UI needs.
5. Errors are normalized and sensitive local paths are not unnecessarily disclosed.

For save operations, use a native save dialog and validate the output target. If the product genuinely needs access to a chosen directory, implement an explicit scoped permission model rather than unrestricted path access.

### Build tooling

- Treat Electron Forge and `electron-builder` as separate packaging choices. Choose one and follow its own configuration, signing, publishing, and updater documentation.
- `electron-vite` is a development/build integration, not a reason to assume a particular packaging or updater stack.
- Do not combine `electron-updater` examples with Forge updater examples without verifying compatibility and ownership of each integration.
- Test packaged applications, not just the development server.

## 7. Tauri 2 engineering

### Architecture

- Frontend runs in the system WebView.
- Rust application code owns privileged operations.
- Frontend-to-Rust communication uses commands and the configured IPC boundary.
- Plugin access is governed by capabilities and permissions; keep these minimal and window-specific where appropriate.

### Security baseline

- Define only the capabilities and plugin permissions the application needs.
- Avoid granting broad filesystem, shell, process, HTTP, or window privileges to every WebView.
- Treat custom Rust commands as privileged APIs. Validate all inputs and enforce authorization and scope checks inside the command implementation.
- Do not assume that declaring a command scope automatically enforces it for custom commands.
- For file access, use native dialogs and narrowly scoped filesystem permissions where appropriate. Canonicalize selected paths, account for traversal and symlink behavior, and enforce allowed roots in Rust.
- Configure a restrictive Content Security Policy based on actual application resources.
- Do not load arbitrary remote scripts or remote content into a privileged WebView.
- Do not run blocking filesystem or CPU-heavy work directly on an async executor thread. Use the appropriate async API or blocking-task mechanism for the installed runtime.
- Keep Rust dependencies and plugins current; review plugin permissions and source before granting access.

### Project setup and build

- Use the official Tauri project generator and the installed Tauri CLI version.
- Verify platform prerequisites before attempting builds. Windows development requires the documented C++ tooling and WebView2; Linux has distribution-specific system dependencies; macOS requires its supported Apple toolchain.
- Keep `src-tauri` configuration, Rust commands, plugin registrations, capability files, and frontend API calls consistent.
- Verify each target's bundle format and installation behavior rather than assuming the development environment represents every OS.

### Auto-updates

- Use the official updater plugin and current documentation for the installed Tauri version.
- Treat update signatures as mandatory security controls, not optional decoration.
- Protect the private signing key outside the repository and CI logs. Distribute only the public verification key.
- Test invalid signatures, interrupted downloads, version rollback policy, and failed update recovery.

## 8. Wails engineering

### Version awareness

- Determine whether the project uses Wails v2 or v3 before reading examples or running commands.
- Use the matching documentation, CLI, templates, lifecycle model, runtime package, and Go APIs.
- Do not copy Wails v2 folder structures or imports into a v3 project, or vice versa.

### Architecture and bindings

- Go owns application services and privileged operations; the frontend consumes the deliberately exposed Go-to-JavaScript bindings/runtime.
- Register only the services needed by the frontend. Treat every exported/bound method as part of the application's privileged API surface.
- Keep methods narrow and business-oriented. Prefer `OpenUserSelectedFile()` over `ReadArbitraryPath(path)`.
- Validate all frontend-provided values again in Go. Apply authorization, path restrictions, resource limits, and context/cancellation handling to expensive or long-running methods.
- Return structured errors and avoid returning internal paths, credentials, or implementation details.
- Do not execute arbitrary shell input or trust frontend-generated TypeScript bindings as a security boundary.

### Platform compatibility

- Verify the active Wails version's supported OS versions, architectures, Go toolchain, and WebView dependencies.
- System WebView behavior and dependencies differ across Windows, macOS, and Linux. Test against the actual supported OS versions and distributions.
- Use the CLI's diagnostics and the official version-specific build documentation before changing system dependencies.

### Packaging and updates

- Follow the installed Wails version's current build, signing, and packaging process.
- Do not claim that a built-in auto-updater exists unless the matching version's official documentation confirms it. If updates are required, choose and document a supported updater or controlled release mechanism.
- Test install, upgrade, uninstall, and user-data retention on each supported platform.

## 9. Filesystem, data, and secrets

- Store user data in the framework's or operating system's per-user application-data location, not beside the executable or inside the installation directory.
- Separate preferences, databases, logs, caches, and user documents.
- Use SQLite or another appropriate embedded store when relational integrity, queries, or transactions are needed; use simple files only when they fit the data model.
- Provide schema migrations and verify upgrades from previous released versions.
- Use atomic writes or safe replacement patterns for critical files.
- Define backup, export, restore, and corruption-recovery behavior where user data matters.
- Store secrets using an operating-system credential store or an appropriately maintained secure-storage integration. Do not store API keys, refresh tokens, or passwords in plaintext configuration, source files, logs, or the frontend bundle.
- Never assume that obfuscation or bundling protects secrets.
- Sanitize logs and crash reports; do not record document contents, credentials, or personal data unless necessary and explicitly designed.

## 10. Native desktop experience

Implement native integrations only when the product needs them. Consider:

- File open/save dialogs and drag-and-drop.
- System tray and application menus.
- Global shortcuts and keyboard navigation.
- Notifications and deep links.
- Single-instance behavior and window lifecycle.
- Startup behavior and background operation.
- File associations and protocol handlers.
- Clipboard, printing, screen capture, or accessibility APIs.

For each integration:

- Check platform availability and permission behavior.
- Implement a clear fallback where an OS does not support the same feature.
- Respect user consent and OS-level controls.
- Handle denied permissions, missing runtimes, and unavailable devices gracefully.
- Test shutdown, restart, sleep/resume, multiple displays, window resize, and high-DPI scaling where relevant.

## 11. Offline-first and local-first behavior

A desktop executable can launch without a network connection, but network-dependent features do not become offline-capable automatically.

When offline support is required:

- Identify which features must work without a network.
- Bundle the application shell and required static assets locally.
- Persist needed data locally with clear sync/conflict behavior if cloud sync exists.
- Queue retryable operations safely and make writes idempotent where possible.
- Display connection and sync state honestly.
- Test first launch offline, prolonged offline use, reconnect, duplicate retries, and conflict recovery.

Do not describe an application as “fully offline” unless its essential workflows have been tested with network access disabled.

## 12. UI, accessibility, and resilience

- Support keyboard navigation, visible focus, semantic controls, screen readers, sufficient contrast, and scalable text.
- Respect platform conventions without forcing inconsistent UI behavior across operating systems.
- Support resizing, minimum window dimensions, high-DPI displays, and appropriate system scaling.
- Handle empty states, loading, cancellation, permission denial, network failure, database errors, and unexpected process termination.
- Avoid blocking the UI thread with filesystem, database, network, or CPU-intensive operations.
- Provide clear progress and cancellation for long-running tasks.
- Persist only the window state and preferences that are useful and safe to restore.

## 13. Packaging, signing, and release engineering

Before release, define:

- Application identifier, product name, versioning policy, icons, metadata, and supported architectures.
- Installer/package formats and installation scope.
- Platform signing and notarization requirements.
- Update channel, manifest/artifact hosting, signature verification, rollout, rollback, and recovery strategy.
- Installation prerequisites such as WebView runtimes and platform libraries.
- Whether uninstall should retain or remove user data, and how users export it.

Typical distribution formats may include Windows installers (for example, MSI or NSIS), macOS DMG/PKG or signed application bundles, and Linux packages such as deb, rpm, AppImage, or Flatpak. Choose the formats that match the users and target distributions; do not claim every format is supported by every framework/toolchain.

Release rules:

- Sign installers and executables as required by the target OS and distribution channel.
- Notarize macOS releases when required for the distribution model.
- Protect signing certificates, updater private keys, and passwords. Never commit them or print them in logs.
- Build and test artifacts for each target OS and architecture. Do not assume a successful build on one OS validates every target.
- Keep release artifacts, checksums/signatures, source revision, and build provenance traceable.
- Test clean install, upgrade, rollback/recovery where supported, and uninstall behavior.

## 14. Testing and verification

A successful development-server launch is not release verification.

Use the project's existing tools and add focused tests for the following layers:

1. **Unit tests:** business logic, validation, data transformations, migrations, and error handling.
2. **Bridge/IPC tests:** valid requests, malformed input, unauthorized sender/window, denied permissions, oversized payloads, and backend errors.
3. **Integration tests:** filesystem dialogs, database operations, native plugins, deep links, tray/menu actions, and update flows.
4. **UI/E2E tests:** primary user workflows, accessibility basics, resize behavior, loading/error/cancel states.
5. **Packaged-artifact smoke tests:** install and launch the actual release build, exercise core workflows, verify app identity/icons, and confirm persistence.
6. **Cross-platform tests:** verify the supported OS versions, architectures, WebView runtimes, and Linux distributions that the project claims to support.

Minimum QA scenarios where applicable:

- Fresh install and first launch.
- Upgrade from the previous released version with existing user data.
- File access outside allowed locations is rejected.
- Malformed IPC/binding inputs are rejected safely.
- Permission denied or missing runtime produces a useful message.
- Offline startup and reconnect behavior match the product promise.
- Interrupted update and failed startup do not destroy user data.
- Uninstall follows the documented data-retention policy.

Run the repository's formatter, linter, type checks, unit tests, integration tests, and production build as applicable. Report exact commands and actual outcomes. Do not say “tested,” “secure,” “production-ready,” or “cross-platform verified” based only on code inspection.

## 15. Recommended development workflow

1. **Inspect:** identify repository structure, framework versions, tools, existing changes, and supported platforms.
2. **Clarify constraints:** establish native features, offline/data requirements, installer/update strategy, minimum OS versions, and security boundaries. Ask only for details that materially block a safe decision; otherwise state reasonable assumptions.
3. **Choose:** compare Tauri, Electron, Wails, or a native alternative against those constraints.
4. **Plan:** define frontend/backend responsibilities, bridge API, persistence, permissions, and release targets before broad changes.
5. **Build a vertical slice:** implement one end-to-end workflow, including error handling and native integration, before expanding.
6. **Harden:** review IPC/bindings, filesystem paths, external URLs, process execution, secrets, CSP, permissions, and update trust.
7. **Verify:** run tests and build the actual package for each available target. Record targets not tested.
8. **Report:** summarize the framework decision, changes, security considerations, commands run, results, remaining risks, and installation instructions.

## 16. Anti-patterns

Never:

- Set Electron `sandbox: false` merely to make an example work.
- Enable Node integration for remote or untrusted renderer content.
- Expose raw Electron IPC, unrestricted filesystem, shell, or process APIs to the renderer.
- Read or write arbitrary user-supplied paths without validation and authorization.
- Assume Tauri scopes automatically secure custom Rust commands.
- Expose broad Tauri capabilities or plugin permissions without need.
- Treat Wails generated bindings or frontend types as a substitute for backend validation.
- Mix Wails v2 and v3 APIs or Tauri v1 and v2 configuration.
- Mix Electron Forge and electron-builder packaging/updater recipes without verifying compatibility.
- Claim a desktop application is offline-capable simply because it is locally installed.
- Claim small bundle size, low memory use, or superior performance without representative measurements.
- Assume cross-compilation or one platform's development build proves another platform's installer works.
- Commit signing keys, private updater keys, credentials, or secrets.
- Delete user data or overwrite project configuration without authorization.

## 17. Expected response and deliverables

For architecture or framework-selection tasks, provide:

- Recommended framework and why it fits the stated constraints.
- Trade-offs and assumptions.
- Proposed process/bridge/data architecture.
- Platform prerequisites and distribution implications.

For implementation tasks, provide:

- Files and features changed.
- Security boundaries and permissions implemented.
- Commands actually run and their results.
- Build artifacts and exact output locations when verified.
- Installation/run instructions.
- Known limitations and untested platforms.

For audits, separate confirmed defects, potential risks, and recommendations. Prioritize exploitable security defects, data loss, update integrity, and release blockers over stylistic preferences.

## 18. Official references and maintenance

Prefer these version-specific official sources when working:

### Electron

- Security checklist: https://www.electronjs.org/docs/latest/tutorial/security/
- Process model: https://www.electronjs.org/docs/latest/tutorial/process-model
- Preload scripts: https://www.electronjs.org/docs/latest/tutorial/tutorial-preload
- IPC: https://www.electronjs.org/docs/latest/tutorial/ipc
- Distribution with Forge: https://www.electronjs.org/docs/latest/tutorial/forge-overview
- Electron Forge: https://www.electronforge.io/

### Tauri

- Tauri 2 security overview: https://v2.tauri.app/security/
- Capabilities: https://v2.tauri.app/security/capabilities/
- Command scopes: https://v2.tauri.app/security/scope/
- CSP: https://v2.tauri.app/security/csp/
- Prerequisites: https://v2.tauri.app/start/prerequisites/
- Updater: https://v2.tauri.app/plugin/updater/

### Wails

- Wails v3 documentation: https://v3.wails.io/
- Wails v3 installation: https://v3.wails.io/getting-started/installation/
- Wails v3 architecture: https://v3.wails.io/concepts/architecture/
- Wails v3 bindings: https://v3.wails.io/features/bindings/methods/
- Wails v2 documentation: https://v2.wails.io/
- Wails project: https://github.com/wailsapp/wails

### Source repositories

- Tauri: https://github.com/tauri-apps/tauri
- Electron: https://github.com/electron/electron
- Wails: https://github.com/wailsapp/wails

These projects are reference implementations, not dependencies that should be installed automatically. Re-check official documentation when framework versions, platform support, security recommendations, or updater behavior change. Do not hardcode GitHub star counts, popularity rankings, or unverified performance claims into this skill.

## Completion standard

A desktop task is complete only to the level actually verified. Distinguish clearly between:

- **Designed:** architecture or plan created, not implemented.
- **Implemented:** code changes made, not necessarily tested.
- **Locally verified:** named checks passed in the current environment.
- **Packaged:** a release artifact was built and its exact path confirmed.
- **Platform verified:** the packaged application was tested on the named OS/version/architecture.
- **Release ready:** security, update, signing, data migration, and distribution requirements have been checked for the intended release.

Never promote one status to a stronger status without evidence.
