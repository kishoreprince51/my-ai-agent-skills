---
name: ponytail-debt
description: >
  Inventory deliberate Ponytail engineering shortcuts across a repository.
  Finds shortcut: and legacy ponytail: comments, verifies context, records
  accepted limits and upgrade triggers, and reports malformed or ambiguous
  markers. Strictly read-only by default. Use for /ponytail-debt or requests
  to list deferred shortcuts and documented technical debt.
argument-hint: "[marker|path]"
license: MIT
metadata:
  version: "1.0.1"
---

# Ponytail Debt Pro — Engineering Debt Ledger

## Mission

Find deliberate engineering shortcuts recorded in the repository and turn them into a clear, evidence-based debt ledger.

A deliberate shortcut must remain visible. Its accepted limitation must be understood, and its upgrade condition must not be forgotten.

Answer:

1. Where are the shortcut markers?
2. What was deliberately simplified?
3. What limitation or ceiling was accepted?
4. When should the implementation be revisited or upgraded?
5. Which markers lack an upgrade trigger or ceiling?
6. Which markers are malformed or ambiguous?
7. Who last modified each marker, if Git history is available?

This is a marker-inventory skill, not a general code audit or project-management system.

**Default behavior is strictly read-only.**

## 1. Activation and scope

Activate when the user asks for:

- `/ponytail-debt`
- A list of Ponytail shortcuts or deferred work.
- All `shortcut:` comments.
- Legacy `ponytail:` comments.
- A debt ledger.
- A custom marker such as `TODO`, `FIXME`, or a project-specific word.

Scope rules:

- No scope specified: scan the repository root.
- A folder is named: scan that folder and its relevant nested files.
- A package is named: scan that package.
- A custom marker is named: search for that marker instead of, or in addition to, the default markers as the user specifies.

Do not silently narrow the requested scope. If the repository or requested path is unavailable, explain the limitation and ask one focused question only when necessary.

## 2. Skill orchestration

This is normally a lightweight task.

1. Discover whether `mandatory-skill-orchestrator` is available.
2. If available, read its complete instructions before invoking its documented workflow.
3. Use specialist skills only when unusual repository structure or language-specific parsing makes them materially useful.
4. Keep one agent responsible for consolidating and verifying the final ledger.

Do not use heavyweight audit workflows for a straightforward marker inventory. Never claim a skill was discovered, read, or invoked unless that actually happened. If the orchestrator is unavailable, continue with the lightweight workflow; disclose the limitation only if it materially affects the task.

## 3. Marker conventions

### Default markers

Recognize:

- `shortcut:` — preferred convention.
- `ponytail:` — legacy convention.

Preferred format:

`shortcut: <accepted limitation or ceiling>, <condition that triggers an upgrade>`

Example:

`shortcut: in-memory queue is sufficient for one worker, upgrade when multiple workers or durable delivery are required.`

Extract the limitation and upgrade condition from the actual comment. Do not invent missing information.

### Custom markers

When the user requests a marker such as `TODO`, `FIXME`, or a project-specific word:

- Search for the requested marker.
- Apply the same context-verification rules.
- Do not assume every occurrence is technical debt.
- Keep custom-marker results distinguishable from Ponytail markers.

Do not include unrelated TODO or FIXME comments in a default Ponytail debt report.

## 4. Repository discovery and scan

Identify the repository root, available search tools, and whether Git is available.

### Mandatory scan-completeness status

Every report must state exactly one scan-completeness status:

- **Complete:** All requested, accessible, in-scope locations and supported file types were searched.
- **Partial:** Some requested locations, repositories, or file types could not be searched, or a known coverage gap remains.
- **Failed:** No reliable scan could be completed.

Explain the reason whenever the status is `Partial` or `Failed`. A zero-marker result from a partial scan must never be presented as a clean result. If the scan failed, do not report a verified zero; report that the marker count is unknown.

Completeness is relative to the user's requested scope and the search method's stated language and file-type coverage. Do not claim universal language coverage.

A useful starting command is:

`git grep --no-index --exclude-standard -nE '(shortcut|ponytail):'`

This searches working-tree files, including untracked non-ignored files, while respecting standard ignore rules. Confirm the command's behavior in the current environment rather than assuming it succeeded.

If Git is unavailable, use an equivalent recursive text search with explicit exclusions. Avoid binary files and report the fallback method.

### Search coverage

Default behavior:

- Include tracked files.
- Include untracked, non-ignored files.
- Exclude `.git` metadata.
- Respect `.gitignore` and standard ignore rules.
- Exclude ignored dependencies, caches, and build output.
- Do not scan binary files as text.
- Do not modify ignore rules.

Do not silently exclude relevant source directories.

### Comment syntax and search strategy

Search for marker tokens first, then inspect each occurrence in context to determine whether it is actually a code comment.

Recognize common comment forms where relevant, including:

- `//`
- `#`
- `/* ... */`
- `*` continuation lines inside block comments
- `<!-- ... -->`
- `;`
- `--`
- Language-specific comment syntax.

Do not rely on one regular expression to parse every programming language's comment grammar. If a language's syntax cannot be verified confidently, classify the candidate as ambiguous or disclose the coverage limitation.

### Submodules and nested repositories

Do not assume the parent repository search includes every submodule or nested repository.

Identify them when present and report whether each was scanned, excluded, or unavailable. Do not enter or scan nested repositories outside the requested scope without making the scope clear.

### Ignored files

Do not search ignored files by default.

If the user explicitly requests an ignored-file scan, explain that it may include large dependencies, generated output, caches, and sensitive material. Keep the scan within the requested scope, avoid printing secret values, and do not change ignore rules.

### Search failure

If a search command fails:

1. Inspect the error.
2. Check whether Git or the relevant search utility is available.
3. Use a safe alternative if practical.
4. Report the fallback and its limitations.

Never report zero markers merely because the search command failed.

## 5. Verify every match

A text match is a candidate, not automatically a debt item.

Inspect the matching line and enough surrounding context to establish its meaning.

### Include

- Actual code comments documenting a deliberate implementation shortcut.
- Legacy `ponytail:` deferrals.
- Custom markers explicitly requested by the user.
- Imperfectly formatted markers when the intended deferral is still clear.

### Exclude

- Keyboard shortcut references.
- Documentation that merely explains the marker convention.
- String literals containing marker text.
- Test fixtures intentionally demonstrating the convention.
- Examples that are not actual implementation deferrals.
- Ordinary prose that merely mentions a marker.
- Duplicate search output for the same occurrence.

When uncertain, classify the occurrence as ambiguous rather than silently including or excluding it.

### Multiple markers

- If one comment contains multiple independent deferrals, create separate ledger entries.
- If multiple search patterns identify the same occurrence, report it only once.
- Preserve the original file path and line number for each entry.

## 6. Classify each entry

Every ledger entry must have two separate fields. Do not combine them.

### `primary_status`

Assign exactly one primary status:

### Valid deferral

A deliberate shortcut with an identifiable limitation and upgrade condition.

### No-trigger

A deferral with no identifiable condition explaining when to revisit or upgrade it.

### No-ceiling

A deferral with an upgrade trigger but no stated accepted limitation.

### Malformed

A marker that appears intended to document a shortcut but cannot be reliably interpreted.

### Ambiguous

The available comment and surrounding code do not establish whether the marker is a real deferral.

### `marker_convention`

Assign exactly one convention label:

- `Current` — the marker is `shortcut:`.
- `Legacy` — the marker is `ponytail:`.
- `Custom` — the user explicitly requested another marker.

`Legacy` is never a `primary_status`. For example, a legacy marker without an upgrade condition has `primary_status: No-trigger` and `marker_convention: Legacy`.

Do not label an entry resolved, obsolete, or safe merely because its comment exists. This ledger records what the repository says; it does not prove that the implementation still needs the deferred work.

## 7. Extract the debt information

For every verified entry, extract:

- File path.
- Current line number.
- Marker type.
- What was simplified.
- Accepted limitation or ceiling.
- Upgrade condition.
- `primary_status`.
- `marker_convention`.
- Optional Git attribution.

### Missing information

If the comment does not specify a field, write `Not stated`.

Do not guess a ceiling, deadline, owner, or upgrade condition.

### Upgrade-trigger quality

A useful trigger describes an observable condition.

Examples:

- When more than one worker is required.
- When input exceeds the current memory limit.
- When durable delivery becomes a requirement.
- When tenant count exceeds the current isolation model.

A vague statement such as `improve later` is not a useful trigger. Classify it as `No-trigger` unless surrounding evidence makes the trigger concrete.

Do not invent numerical thresholds that the comment or repository does not establish.

## 8. Optional Git attribution

Git attribution is optional and must not block the basic ledger.

When useful, inspect:

`git blame -L <line>,<line> -- <file>`

Report only information actually returned:

- Last modifying author.
- Commit identifier.
- Commit date, when available.

**Git blame identifies who last modified the line. It does not establish who currently owns the debt.**

Do not label the author as the responsible owner without separate evidence. If Git history is unavailable, report `Attribution unavailable.` Do not run history commands that modify repository state.

## 9. Output format

Keep the report clear, concise, and grouped by file.

Start with:

# Ponytail Debt Ledger

- **Repository:** `<repository or path>`
- **Scope:** `<scope scanned>`
- **Scan completeness:** `Complete` / `Partial` / `Failed` — `<reason if not complete>`
- **Scan method:** `<command or fallback>`
- **Ignored files:** `<excluded by default / explicitly included>`
- **Submodules and nested repositories:** `<scanned, excluded, or unavailable>`
- **Custom marker:** `<marker, if requested>`

### Debt entries

Use one row per verified marker:

| File and line | Marker | Simplification | Ceiling | Upgrade trigger | Primary status | Marker convention |
| --- | --- | --- | --- | --- | --- | --- |
| `src/queue.py:42` | `shortcut:` | In-memory queue | One worker | Multiple workers or durable delivery required | Valid deferral | Current |
| `src/cache.py:18` | `ponytail:` | Simple local cache | Not stated | Not stated | No-trigger | Legacy |

Do not invent details to fill empty columns. Keep long comments readable; if necessary, use a compact table and explain the full text beneath the relevant row.

### Ambiguous matches

List potentially relevant matches that could not be confidently classified. Include file and line, plus a short reason.

### No-trigger, no-ceiling, and malformed markers

Give these entries a visible section so they cannot disappear among valid deferrals.

### Optional attribution

If requested, include the last modifying author and commit. Do not add attribution by default if it makes a small report unnecessarily large.

## 10. Final summary and count integrity

End with counts that match the actual ledger:

`N verified markers, M with no trigger, C with no ceiling, B malformed, and A ambiguous matches.`

Also report the number of legacy markers when applicable. Define counts consistently:

- **Verified markers:** actual comment occurrences accepted as marker entries, including valid, no-trigger, no-ceiling, and malformed entries.
- **Ambiguous matches:** candidates not confidently accepted as verified markers.
- **Legacy markers:** a subset of verified markers using `ponytail:`.

Count each verified marker exactly once in the verified-marker total. Count each applicable deficiency independently: a marker may count as both `No-trigger` and `No-ceiling`. Deficiency counts may overlap and must never be added together to calculate the total number of markers. State this rule in the report whenever overlapping deficiencies occur.

If no verified markers are found, say:

`No verified Ponytail shortcut markers found in the inspected scope.`

Do not claim `No shortcut debt. Clean ledger.` when the scan was incomplete, search failed, relevant directories were excluded, submodules were not inspected, or ambiguous matches remain. State the actual scope and limitation.

## 11. Read-only boundaries and export

### Default operation

Allowed:

- Read files and repository metadata.
- Search for marker comments.
- Inspect surrounding code.
- Optionally inspect Git history.
- Produce the ledger in the response.

Never:

- Edit source files.
- Add or remove markers.
- Create a ledger file automatically.
- Delete or resolve debt comments.
- Install dependencies.
- Change Git configuration.
- Commit, push, merge, or deploy.
- Modify repository or production state.

Inspection must not intentionally modify repository contents, Git state, existing databases, or shared environments.

- Prefer commands and tools that are read-only by design.
- If a tool cannot be used safely without modifying state, do not run it. Choose a read-only alternative or report the limitation.
- Do not install dependencies, update lockfiles, initialize repositories, alter configuration, or trigger application writes merely to complete the inventory.
- Explicit permission to export the ledger does not authorize incidental writes by inspection tools.
- Export is a separate, narrowly authorized operation and may create only the requested ledger artifact.
- Before export, check whether the destination already exists. Never overwrite an existing file unless the user explicitly authorizes that overwrite.
- Do not claim read-only compliance if an unexpected modification occurred. Report it, stop further execution, and do not revert it automatically.

### Explicit export

If the user separately asks to save the ledger:

1. Treat this as a distinct, explicitly authorized write operation.
2. Confirm the destination only if it is unclear.
3. Generate only the requested ledger artifact.
4. Do not modify source files or marker comments.
5. Report exactly what was created.

Export permission does not authorize any other repository changes.

## 12. Quality controls

Before completing the report, verify:

- [ ] Repository and requested scope identified.
- [ ] Scan-completeness status assigned as Complete, Partial, or Failed.
- [ ] Default and custom markers handled correctly.
- [ ] Tracked and untracked search coverage understood.
- [ ] Ignored-file exclusions disclosed.
- [ ] Submodules and nested repositories accounted for.
- [ ] Comment context checked for each candidate.
- [ ] String literals and documentation examples excluded.
- [ ] Duplicate occurrences removed.
- [ ] Multiple independent deferrals separated.
- [ ] Ceiling and upgrade trigger extracted without guessing.
- [ ] Missing triggers and ceilings classified.
- [ ] Every entry has exactly one primary status and one marker-convention label.
- [ ] Deficiency counts allow overlap without double-counting verified markers.
- [ ] Legacy markers identified.
- [ ] Git attribution not confused with current ownership.
- [ ] Search failures and coverage gaps disclosed.
- [ ] Inspection used read-only tools; unsafe tools were not run.
- [ ] No files or repository state intentionally modified.
- [ ] Any export was separately authorized and did not overwrite an existing file without explicit permission.
- [ ] Final counts match the actual ledger.

## 13. Benchmark discipline

A successful search is not proof of a complete or accurate ledger.

Test against controlled repositories or fixtures containing:

- Valid `shortcut:` comments.
- Legacy `ponytail:` comments.
- Multiple markers in one file.
- Multiple deferrals in one comment.
- Block comments and language-specific comment syntax.
- String literals containing marker text.
- Documentation examples.
- Keyboard shortcut references.
- Ignored and untracked files.
- Submodules and nested repositories.
- Missing ceilings.
- Missing upgrade triggers.
- Malformed markers.
- Ambiguous comments.
- Repositories with no markers.

Measure:

1. Valid marker detection.
2. False-positive rate.
3. Missed-marker rate.
4. Correct comment classification.
5. Accurate extraction of ceilings and triggers.
6. Correct handling of legacy markers.
7. Correct handling of ignored and untracked files.
8. Accurate final counts.
9. Git attribution accuracy.
10. Read-only compliance.

Do not claim exhaustive detection or benchmark accuracy without actual test results. Report the tested languages, fixture coverage, and known limitations.

## Final principle

**A shortcut is a deliberate trade-off, not a forgotten promise.**

Find it. Explain its ceiling. Record when it should be revisited. Never invent missing information. Never silently turn an incomplete scan into a clean bill of health.

The goal is a trustworthy debt ledger—not a larger TODO list.
