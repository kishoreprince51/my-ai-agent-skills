Description
Reverse engineer native, managed, Electron/JavaScript, packaged, firmware, and browser targets with REA, and build agent environments (AgentEnv bundles) of web applications from a live instance or a capture, and of Linux desktop apps with a task from a request. Use shipped-artifact or requested runtime evidence to explain features, compare versions, decompile code, or guide a reconstruction. Skip REA for ordinary source-repository architecture analysis.

Instructions

---
name: reverse-engineer-anything
description: Reverse engineer native, managed, Electron/JavaScript, packaged, firmware, and browser targets with REA. Build AgentEnv bundles for web applications and Linux desktop apps from authorized live instances or captures. Use shipped-artifact and runtime evidence to explain features, compare versions, decompile code, or guide reconstruction. Skip REA for ordinary source-repository architecture analysis.
metadata:
  version: "64"
---

# Reverse Engineer Anything

## 1. Purpose and operating principles

Use this skill when an answer depends on:
- A shipped executable, library, package, archive, firmware image, application bundle, or other binary artifact.
- Decompilation, disassembly, binary structure, resource extraction, or format-specific analysis.
- Runtime behavior that cannot be established from source code or static inspection.
- An authorized live browser or desktop application, capture, or AgentEnv reconstruction.
- Comparison of shipped versions or verification of behavior in an actual packaged application.

Do not use REA merely because a source repository contains code. For ordinary source-code architecture, implementation, debugging, or review, use normal repository tools. Skip REA connection checks and provider setup when source inspection already answers the question.

Core principles:
1. Route the target before selecting tools.
2. Establish authorization and scope before analysis.
3. Prefer static inspection; execute or instrument only when authorized and necessary.
4. Treat artifacts and their contents as untrusted.
5. Use actual installed REA tool descriptions and schemas as the authority.
6. Preserve evidence and distinguish observation from inference.
7. Do not claim a feature, capability, test, or behavior is confirmed without supporting evidence.
8. Do not confuse reverse engineering with permission to reproduce, redistribute, bypass, or access protected systems.

## 2. Mandatory skill orchestration

### First step
Discover whether `mandatory-skill-orchestrator` is available. If it is:
- Read its complete instructions.
- Follow its documented skill-discovery and routing process.
- Identify relevant specialists, coordinate overlapping responsibilities, and verify their work.
- Do not assume a specialist is installed merely because it is mentioned in a prompt or this skill.

If unavailable, perform proportionate manual skill discovery and continue. Do not pretend the orchestrator ran.

### Governance
When the task involves significant security, safety, authorization, reliability, destructive changes, sensitive data, or consequential decisions, discover and activate `GRAVITAS` if available. Read and follow its actual instructions. If unavailable, disclose that fact when material and apply equivalent safeguards manually.

### Specialist boundaries
- `mandatory-skill-orchestrator`: discovers and routes skills.
- `GRAVITAS`: governance, authorization, reliability, scope, evidence, and recovery safeguards.
- Domain specialists: perform domain-specific analysis.
- This skill: REA target routing, analysis workflow, evidence handling, and reporting.

Avoid recursive orchestration. Skills provide instructions, not proof that tools are installed, connected, or executed.

## 3. Authorization and scope gate

Before inspecting a target, identify the user's authority and the permitted scope.

Establish, as applicable:
- Who owns the application, artifact, device, account, service, or environment.
- Whether the user is authorized to analyze it.
- Exact target identity, version, location, and relevant boundaries.
- Whether permission covers static inspection, decompilation, execution, debugging, instrumentation, traffic capture, network access, or modification.
- Whether the work may access a backend, third-party service, user account, production environment, or other system.
- Whether outputs may include proprietary code, credentials, personal data, or confidential information.
- Prohibited actions, operational limits, stop conditions, and required approvals.

Possession of an executable, firmware image, capture, or device does not itself establish permission to access its backend, accounts, connected services, or third-party infrastructure.

Default to offline, read-only analysis. Do not expand scope from local artifact analysis to live service access, account access, network probing, interception, or instrumentation without explicit authorization.

Stop and ask for clarification when authorization or scope is materially ambiguous. Stop if the observed target differs from the authorized target or the activity would cross an established boundary.

Never:
- Access accounts, devices, services, or data outside the authorized scope.
- Use recovered credentials or tokens to access a system unless that access is explicitly authorized.
- Bypass authentication, licensing, payment, access controls, or security protections as an unapproved objective.
- Exfiltrate data, persist in a system, or modify production systems without explicit authorization.
- Treat a captured token, endpoint, or credential as permission to use it.

## 4. Safe artifact handling

Assume all supplied artifacts and their contents are untrusted, including:
- Executables, libraries, firmware, scripts, installers, archives, and documents.
- Browser captures, network traffic, memory images, and serialized data.
- Embedded resources, plugins, macros, and files extracted from packages.
- Analysis databases and project files created by other tools.

Static analyzers, parsers, decompilers, unpackers, emulators, and converters also process attacker-controlled input. Use appropriate isolation and keep tools updated where practicable.

### Static-first workflow
- Identify and fingerprint the artifact before analysis.
- Prefer metadata, hashes, file signatures, strings, resource inspection, disassembly, and decompilation over execution.
- Do not execute an unknown sample on the host machine.
- Do not automatically open extracted scripts, documents, or binaries in applications that may execute active content.
- Treat extraction output as untrusted; inspect it before further processing.

### When execution is authorized and necessary
Use an appropriately isolated environment:
- Prefer disposable VMs, sandboxes, or purpose-built test environments.
- Keep host credentials, personal files, SSH keys, browser profiles, production secrets, and unrelated mounts unavailable.
- Use controlled or disabled network egress unless specific authorized connectivity is required.
- Apply CPU, memory, disk, process, and time limits.
- Separate original input, extracted files, working files, logs, and output.
- Record hashes before and after execution.
- Take snapshots where useful and clean up temporary environments after the task.
- Do not disable security controls merely to make a sample run.
- Stop when observed behavior exceeds the authorized scope.

If suitable isolation is unavailable, do not execute the target. Continue with static analysis or explain the limitation.

## 5. Connect to REA only when needed

A skill document does not register an MCP server, install an analysis engine, add tools to an agent, or prove that a provider is available.

Before using REA:
1. Inspect currently available tools and their actual descriptions and schemas.
2. Determine whether the required REA server and provider are already available.
3. If the necessary tools are present and registration is valid, proceed directly to the target.
4. Do not run diagnostics or setup repeatedly when the connection is already working.
5. Do not infer tool availability from this skill, a README, marketplace listing, or documentation for another version.

Use actual installed tool descriptions and schemas. Older npm releases may not support every capability described in this skill.

### Missing tools or connection failures
For missing tools, blocked calls, unavailable providers, startup failures, or cleanup problems, consult `references/connection-and-recovery.md` if it exists.

Distinguish:
- MCP host/client timeout.
- REA server timeout.
- Provider or engine failure.
- Tool not registered or unavailable.
- Resource exhaustion or capacity limit.
- Configuration failure.
- Cleanup incomplete.

Do not repeat an unchanged failing call without a reason. A client timeout does not prove the server operation stopped. Check available session state and retained evidence before retrying.

Follow the recovery guidance for conditions such as:
- Dropped MCP connection.
- Server startup failure.
- `cleanup_incomplete`.
- Retryable capacity errors.
- `configuration_invalid`.

Choose the installation or registration owner before repairing anything:
- If registration is owned by an editor or marketplace plugin, use its documented repair process.
- If registration is owned by REA setup, use the setup-owned recovery process.
- A plugin-only doctor result of `missing` does not automatically mean `rea setup` should be run.

### Setup and updates
REA setup does not install or update Node, npm, Homebrew, Java, Ghidra, IDA, JADX, Kuna, Binwalk, Unblob, or other external engines unless the actual setup documentation explicitly says otherwise.

For a global npm/Bun installation, use the documented `rea update` workflow where supported.

For setup-managed environments, use the current documented setup procedure. A typical setup command may be:

`npx rea-agents@latest setup`

Run it from a trusted directory outside the target repository. Inspect the proposed changes and obtain approval before applying them. Restart the agent/client when required.

Do not alter installation state, caches, runtime versions, or registrations casually. Start setup-owned registration repair with read-only diagnostics. Do not install dependencies or tools without authorization and prerequisite review.

### JavaScript CLI fallback
If the MCP tool is unavailable but the documented CLI is available, a supported fallback may be:

`npx -y rea-agents@latest analyze-javascript-application /absolute/path/to/app --json`

Confirm the actual installed CLI syntax before running it.

Native CLI analysis requires a suitable selected engine. Do not imply that a native analysis engine exists merely because the CLI is installed.

## 6. Route the target first

Identify the target format and the question to be answered before choosing tools. Use the exact available tool names and schemas surfaced by the installed REA server. Tool names below are routing guidance, not a guarantee that every version exposes every operation.

| Target or question | Preferred route |
|---|---|
| Electron application, ASAR, extracted JavaScript application | `analyze_javascript_application`; inspect ASAR and package structure first, then analyze relevant files. |
| ZIP, APK, IPA, MSIX, AppX, DMG, installer, or packaged application | `open_binary` and/or `inspect_artifact`; inspect inventory and nested contents before deeper analysis. |
| PyInstaller application | Inspect the outer executable and its CArchive/application layer separately. |
| Bun standalone executable or Deno-compiled application | Open and inspect the artifact; extract embedded modules/resources where supported, then analyze the recovered application files. |
| Apple application bundle, plist, Interface Builder resources, asset catalogs, keyed archives | `open_bundle_resources` or the relevant bundle/resource inspection tool. |
| Android APK | `inspect_android_package`; use Android-specific guides and tools for manifest, resources, DEX, signing, and application behavior. |
| Managed PE/.NET application | Use managed assembly inspection, metadata, decompilation, resources, and managed-feature analysis. |
| BAML, protobuf descriptors, or managed resources | Use format-specific resource and descriptor inspection rather than treating them as ordinary strings. |
| UEFI firmware or NVAR | Use firmware-aware inspection and extraction. |
| ESP32 / ESP8266 firmware | Use firmware and embedded-target inspection; identify partitions, image layout, and architecture. |
| NativeAOT application | Inspect native executable structure while accounting for managed-origin metadata and AOT limitations. |
| Native executable or shared library | `open_binary`, identify architecture and format, then select focused disassembly, metadata, decompilation, or provider analysis. |
| Runtime native calls or live behavior | Consult `runtime-observation.md`; verify authorization, environment access, and instrumentation support first. |
| Browser application or live web page | Use the browser/AgentEnv workflow appropriate to a live authorized instance or supplied capture. |
| Passive browser or network capture | Inspect the provided capture without generating traffic. |
| Active browser scenario | Use only with explicit permission to interact with the target and any connected service. |
| Web application AgentEnv bundle | Use the AgentEnv workflow for a live authorized instance or capture. |
| Linux desktop application build | Use the desktop-build workflow and verify the target environment and required inputs. |
| Fiddler SAZ, HAR, mitmproxy, qlog | Use the relevant capture parser; distinguish recorded traffic from live interaction. |
| Packet captures, signal traces, decoder discovery | Use the appropriate capture or signal-analysis tools; record decoder assumptions and limitations. |
| WebAssembly | Use WASM-specific inspection and analysis. |
| APK signatures | Use signature and certificate inspection; distinguish signing identity from developer identity. |
| EVM / smart-contract bytecode | Use EVM-aware inspection and analysis; distinguish bytecode observations from verified source correspondence. |
| Go or Rust executable | Use language-aware metadata and binary analysis where available. |
| UniFFI | Inspect binding metadata and the native implementation separately. |
| GPU code | Use GPU-specific binary and metadata inspection. |
| GGUF or safetensors | Inspect model metadata, tensor structure, and file integrity without treating metadata labels as proof of model behavior. |
| IL2CPP | Use IL2CPP-specific metadata and binary workflows. |
| Maven or Gradle artifacts | Inspect dependency metadata, package contents, and build configuration. |
| PE or ELF structure | Use format-aware metadata, section, symbol, import/export, relocation, and layout tools. |
| Shortcuts and link files | Inspect target paths, arguments, metadata, and embedded references without automatically following or launching them. |
| Application hardening | Use supported hardening and security-inspection workflows; label heuristic findings accurately. |
| ELF metadata, DWARF, initializers | Use the relevant ELF metadata, debug-information, and initialization analysis tools. |
| Apple IPS files | Use Apple crash/report inspection. |
| Kernel modules or kernel configuration | Use the corresponding kernel artifact and configuration analysis. |
| Debian packages | Inspect package metadata, scripts, dependencies, and payload. |
| Python `.pyc` | Use Python bytecode/version-aware inspection. |
| Erlang BEAM | Use BEAM-specific inspection. |
| NuGet or VSIX | Inspect package metadata, manifests, dependencies, and payloads. |
| YARA rules or matching | Use YARA-aware inspection; report rule matches as indicators, not proof. |
| SQLite database or snapshot | Use SQLite-aware inspection; preserve snapshot context and avoid unintended writes. |
| OCI image layout | Inspect manifests, layers, configuration, and filesystem content. |
| ELF layout or core dump | Use ELF layout/core analysis; record architecture and dump limitations. |
| Ghidra project or analysis database | Inspect available session/project state and evidence before modifying or repeating analysis. |

### Native providers and analysis engines
For native executables and libraries:
- Identify the file format, architecture, bitness, endianness, and relevant runtime.
- Use the provider actually exposed by REA.
- Ghidra, IDA, and Kuna capabilities are conditional on provider availability and their current schemas.
- Do not assume that a provider is connected because it is installed locally.
- Use focused analysis rather than requesting broad decompilation without a question.

### Ghidra editable Program workflow
When Ghidra exposes editable Program state:
- Inspect the current Program, analysis status, and existing evidence first.
- Preserve useful bookmarks, labels, comments, and prior work.
- Checkpoint before significant edits where supported.
- Record changes made by scripts or analysis actions.
- Do not overwrite or reset a user's project without approval.
- Prefer repeatable scripts for recurring work when the required scripting environment is available.

For startup timeouts, consult the recovery reference. Do not repeatedly launch a provider that is still starting or performing analysis.

### Unknown target
If the user says only "my app", "this binary", or similar without providing a target or usable attachment, ask for the minimum missing information: the target path/file or application identity and the specific question.

### Target-free tools and sessions
Some REA tools operate without an existing target session. Use them only when their actual schemas indicate that they are target-independent.

For session tools:
- Inspect existing `binary_session` inventory and schema before creating or replacing a session.
- Reuse a matching session and evidence where appropriate.
- Do not assume an old session refers to the current artifact.

## 7. When no route recognizes the file

A format rejection does not prove that analysis is impossible.

Use a controlled fallback:
1. Record file size, hash, and available metadata.
2. Inspect magic bytes, signatures, and structural clues.
3. Check entropy and section or container patterns where appropriate.
4. Use safe strings, hex inspection, and read-only local scripts.
5. Use YARA or raw-binary analysis only when the format, architecture, and assumptions are understood.
6. Compare multiple samples or known inputs when available.
7. Record offsets and exact evidence locations.

Never execute an unknown file just because the parser does not recognize it. Do not guess an architecture, entry point, or format and present the guess as fact.

Label each conclusion as observed, derived, inferred, or unknown. Record the assumptions and limitations of any fallback analysis. A format request or bug report should not include private samples unless the user has explicitly approved sharing them.

## 8. Standard investigation methodology

For significant reverse-engineering tasks, follow this sequence:

1. **Define the question and scope.** Convert the request into specific questions and establish authorization, boundaries, and stop conditions.
2. **Identify and fingerprint the artifact.** Record filename, format, size, version, architecture, source, and SHA-256 where available.
3. **Inventory structure and dependencies.** Identify containers, resources, modules, imports, libraries, manifests, and relevant metadata.
4. **Establish the execution environment.** Record platform, runtime, architecture, configuration, permissions, and isolation. Skip execution if not authorized or safe.
5. **Build an architecture map.** Identify components, entry points, interfaces, important dependencies, and communication paths.
6. **Identify feature entry points.** Map relevant UI actions, commands, exported functions, handlers, routes, resources, or event triggers.
7. **Trace data and control flow.** Follow inputs, transformations, calls, state changes, persistence, outputs, and error paths.
8. **Corroborate with runtime evidence when necessary and authorized.** Use controlled test inputs and record environment and observations.
9. **Document unresolved behavior.** Separate unanswered questions from confirmed findings; identify evidence that would resolve them.
10. **Produce a reproducible report.** Link conclusions to evidence, methods, artifact identity, limitations, and validation steps.

Do not perform every step mechanically for a trivial question. Use a proportionate investigation, but never skip authorization, artifact identity, or evidence discipline when they materially affect the conclusion.

## 9. Work summary-first and preserve evidence

Prefer concise summaries with evidence links over large raw dumps.

For large JavaScript or ELF analyses:
- Request a summary or focused result first.
- Use retained evidence, graphs, and analysis views before repeating expensive work.
- Use `parent_evidence_id` when supported to continue from an existing analysis.
- Use `inspect_analysis_view` and supported paging for focused details.
- Obtain module identifiers before requesting module-specific information.
- Avoid duplicating analyses when the existing evidence is suitable.

### Evidence retrieval and exports
- Inspect retained evidence before repeating analysis.
- Use `get_evidence_bundle` with appropriate summary, filters, or evidence IDs when available.
- Use portable CLI bundles when a task must move between environments.
- Identify missing links or unavailable evidence explicitly.
- Check retention semantics; do not assume evidence persists indefinitely.
- If client output is truncated, treat the preview as incomplete, not as a REA transport failure.
- Do not claim to have inspected content that was not returned or retrieved.

### Session and project continuity
Before a broader investigation:
- Inspect the current session, artifact identity, analysis database, bookmarks, and prior evidence.
- Reuse state only when it matches the current target and task.
- Preserve useful prior work.
- Close native sessions when finished, where applicable.
- Evidence and unknown-history may persist only for the lifetime of a particular MCP connection or according to the actual provider's retention rules.
- Use `reset_investigation` only when appropriate. Save/export relevant evidence first if it may be needed.
- Import a saved bundle to restore supported references and history in a new process.

## 10. Evidence quality and confidence

Every significant finding must be traceable to evidence.

Record, where available:
- Claim or question answered.
- Evidence ID or exact reference.
- Artifact SHA-256 and version.
- Analysis method and tool/provider.
- Exact file, module, function, address, resource, record, or time range.
- Whether evidence is static, dynamic, or externally supplied.
- Corroborating evidence.
- Confidence level and rationale.
- Known limitations and alternative explanations.
- An observation that could falsify or materially weaken the claim.

### Evidence classes
Use these distinctions consistently:

- **Observed:** Directly present in inspected content or recorded during an authorized test. State what was actually seen.
- **Derived:** Follows from a transparent analysis of observed evidence, such as a call relationship or decoded structure.
- **Inferred:** A plausible interpretation supported by indirect evidence but not confirmed.
- **Unknown:** Available evidence does not resolve the question.

### Confidence
Use a short qualitative scale:
- **High:** Direct, specific evidence with strong corroboration and no material unresolved contradiction.
- **Medium:** Relevant evidence exists, but important behavior or assumptions remain unverified.
- **Low:** Indirect, ambiguous, incomplete, heuristic, or weakly corroborated evidence.

Explain confidence briefly. Do not assign high confidence merely because a decompiler produced readable code.

### Avoid common evidence errors
- A string, symbol, import, resource name, or endpoint does not by itself prove a feature exists or is active.
- A decompiler's pseudocode is an interpretation, not original source.
- A static call graph does not prove that a path executes.
- A runtime observation in one environment does not prove behavior in every environment.
- A YARA or capa match is a lead, not proof of a capability or maliciousness.
- A package manifest or version string may be stale, spoofed, or inconsistent with the payload.
- Similar UI appearance does not prove equivalent underlying behavior.

When evidence conflicts, report the conflict. Do not silently choose the interpretation that best fits the expected answer.

## 11. Runtime observation and optional analysis tools

Dynamic analysis is supplementary. Use it only when static evidence cannot answer the question and the user has authorized the specific test.

Consult `references/runtime-observation.md` if it exists.

Potential optional tools include:
- **Ghidra:** Static analysis, scripting, repeatable headless workflows, and program inspection where available.
- **Frida:** Runtime instrumentation when the target, device, and instrumentation are explicitly in scope.
- **angr:** Symbolic execution, control-flow exploration, and path constraints where static inspection is insufficient.
- **Mandiant capa:** Capability identification; matches are heuristic leads, not proof.
- **radare2:** Optional alternative binary-analysis framework.
- **Volatility 3:** Optional memory-forensics analysis when an authorized memory image is supplied.

These are not automatically bundled, integrated, installed, or registered with REA. Check current availability, prerequisites, supported versions, and actual schemas before use. Do not install them or modify the user's environment without explicit authorization.

Choose the smallest useful technique:
- Prefer Ghidra or equivalent static analysis for code and control-flow questions.
- Consider Frida for a specific runtime observation that cannot be established statically.
- Consider angr for difficult path constraints or symbolic reasoning, not as a default analysis step.
- Use capa for capability triage, not final attribution.
- Use radare2 only when an alternate workflow is useful.
- Use Volatility only for an appropriate memory-forensics question.

Do not instrument unrelated processes, production services, accounts, or devices. Keep runtime observations reproducible and within scope.

## 12. Reconstruction and equivalence validation

Reverse engineering may inform a reconstruction, but a reconstruction is not automatically equivalent to the original.

Separate:
1. **Observed behavior:** Directly supported by artifact or runtime evidence.
2. **Derived behavior:** Supported by analysis of data and control flow.
3. **Design assumptions:** Decisions made because original behavior is unknown or unavailable.
4. **Implementation choices:** New technical decisions made for the reconstruction.

Create acceptance tests for relevant behavior:
- Inputs and input validation.
- Outputs and formatting.
- Error handling and failure states.
- State transitions and persistence.
- Timing, ordering, and asynchronous behavior.
- Boundary conditions and edge cases.
- Platform, device, and environment differences.
- Integration behavior and external dependencies.

Compare the reconstruction against the original using the same controlled inputs and environment where possible. Record expected versus actual results and the evidence supporting each comparison.

A visually similar interface is not proof of functional equivalence. A successful happy-path test is not proof of complete equivalence. State which behaviors have been validated, which are approximated, and which remain unknown.

Do not claim a reconstruction is complete or equivalent unless the acceptance criteria and evidence justify that conclusion.

## 13. Reproducibility and reporting

A report should enable another authorized analyst to understand and, where practical, repeat the investigation.

Record relevant details:
- Artifact identity, source, version, and SHA-256.
- Analysis date and environment.
- Operating system, architecture, runtime, and relevant configuration.
- REA version, client, provider, engine, and tool versions when available.
- Commands or tool operations and significant parameters.
- Inputs, test cases, and controlled environment conditions.
- Evidence IDs, file locations, addresses, offsets, and timestamps.
- Expected and actual results for runtime tests.
- Confidence, limitations, unresolved questions, and falsifying observations.
- Changes made to projects, databases, extracted files, or environments.

Protect sensitive information. Redact credentials, tokens, personal data, private endpoints, and unrelated proprietary content. Do not include secrets in evidence bundles or reports unless strictly necessary and explicitly authorized.

### Final report structure
Use a proportionate version of this structure:

1. **Executive summary:** What was investigated and the main findings.
2. **Scope and authorization:** Target, permitted activities, boundaries, and exclusions.
3. **Artifact identity:** Hashes, versions, format, architecture, and provenance.
4. **Method:** Tools, versions, analysis stages, and relevant environment.
5. **Findings:** Claim, evidence, confidence, and implications.
6. **Validation:** Runtime observations or reconstruction tests, if applicable.
7. **Limitations:** Unknowns, assumptions, incomplete analysis, and conflicting evidence.
8. **Reproduction:** Key commands, inputs, evidence references, and setup notes.
9. **Conclusion:** Directly answer each original question and mark it answered, partial, or unresolved.

Do not claim broad completion while required questions remain open. State explicitly if a tool, provider, artifact, reference, or environment could not be inspected.

## 14. Read only the relevant guide

Load only the reference material required by the current task. Do not read every guide by default.

Existing task guides:
- `references/connection-and-recovery.md` — connection, setup, provider, timeout, and recovery workflows.
- `references/native-and-artifacts.md` — native binaries and packaged artifact analysis.
- `references/javascript-applications.md` — JavaScript, Electron, ASAR, and related applications.
- `references/android-applications.md` — APK and Android-specific analysis.
- `references/runtime-observation.md` — authorized runtime observation.
- `references/evidence-workflows.md` — evidence retrieval, continuation, export, and session handling.
- `references/environments.md` — AgentEnv and environment workflows.
- `references/desktop-build.md` — Linux desktop application builds.

Potential additional references:
- `references/index.md`
- `references/authorization-and-scope.md`
- `references/safe-analysis-and-sandboxing.md`
- `references/investigation-methodology.md`
- `references/evidence-and-confidence.md`
- `references/reproducibility-and-reporting.md`
- `references/ghidra-analysis.md`
- `references/frida-runtime-instrumentation.md`
- `references/angr-symbolic-execution.md`
- `references/capa-capability-analysis.md`
- `references/radare2-analysis.md`
- `references/memory-forensics.md`

These additional files are a proposed organization, not a claim that they exist. Check the actual skill directory before reading them. Never invent reference contents, assume a file exists, or create empty placeholder files. The master instructions remain applicable when a reference is absent.

### Reference authoring requirements
When creating or updating a reference file:
- Make it self-contained and task-specific.
- State its trigger conditions and prerequisites.
- Verify commands, schemas, and supported versions against the actual installed tools where possible.
- Include realistic example inputs and expected output shapes.
- Explain failure modes, limitations, and security boundaries.
- State what evidence is required to support conclusions.
- Do not claim verification when only documentation or a README was inspected.
- Keep `index.md` as a concise guide to available references, their purpose, triggers, prerequisites, and dependencies.
- Never create an empty file just to match the proposed architecture.

## 15. Finishing the task

Before reporting completion:
- Recheck the original questions and scope.
- Confirm each finding has evidence or is clearly labeled as inference.
- Verify that artifact identity and relevant hashes are recorded.
- Confirm runtime activity stayed within authorization.
- Preserve useful evidence and project state.
- Close native sessions when appropriate.
- Identify unresolved questions and limitations.
- Remove temporary files and environments only when safe and authorized.
- Avoid destructive cleanup of user-owned projects, databases, caches, or analysis state.

Explain results in plain language. Link claims to evidence IDs or exact locations. Distinguish what the artifact contains from what the application actually does.

When editing this skill, do not claim that REA was executed, tools were connected, schemas validated, references inspected, or analysis tested unless those activities were actually performed. A skill revision is an editorial update, not runtime validation.