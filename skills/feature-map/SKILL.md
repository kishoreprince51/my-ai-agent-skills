---
name: feature-map
description: Use the Onyx feature map (.agents/feature-map/) to understand product behavior, locate responsible code, trace change impact, and review feature changes. Verify map claims against current source and tests; do not treat the map as implementation proof.
---

# Onyx feature map

`.agents/feature-map/` explains Onyx's product surfaces, responsibilities, relationships, contracts, design reasons, and known issues. It is an **architectural navigation aid**, not a substitute for source code, tests, or observed runtime behavior. Do not merely restate code.

## Find the component

1. For a new task, start with the Common tasks table in `.agents/feature-map/INDEX.md` and read `.agents/feature-map/CROSS-CUTTING.md` for shared concerns.
2. For a code path, consult `.agents/feature-map/PATHS.md`. Apply the **longest matching prefix**. A path under `## Not mapped` has no mapped component; an uncovered path is unmapped. Say so, then inspect the nearest code and tests directly.
3. Before interpreting terminology, consult `.agents/feature-map/GLOSSARY.md`; terms such as Persona, Tool, turn and SearchDoc may have multiple meanings.
4. If a referenced file is missing, inaccessible, inconsistent, or stale, **do not pretend the map is complete**. Report the exact missing path or discrepancy and use repository code, tests, schemas, history, and available docs as fallback evidence. Do not invent component documents or mappings.

## Before you change code

Read the relevant document under `.agents/feature-map/components/` when present. Read **User experience** (or **Callers** for an internal building block) to understand expected behavior, then **Contracts and traps**, then task-relevant **Recipes**. Follow `[[component]]` links under **Dependencies** for every affected area, including linked components beyond the first hop when a contract or shared behavior crosses boundaries.

Before editing, produce a concise impact inventory:
- Intended user-visible or caller-visible behavior and the actual code path.
- Direct callers and dependencies, plus relevant indirect callers, downstream consumers and cross-cutting behavior.
- API, database/schema, event/queue, configuration, authentication/authorization and frontend/backend contracts as applicable.
- Tests currently protecting those contracts and tests missing for plausible regressions.
- Components that may regress even if local component tests pass.
- Known limitations and uncertainties requiring verification or an explicit design decision.

Do not infer isolation from a standalone component document. Trace the actual usage graph through source references, interfaces, schemas, routes, events and tests as appropriate to the change. Keep analysis proportional to risk and scope.

## Trust and impact analysis

**The map describes intended architecture but is not authoritative evidence of current implementation.** Verify task-relevant map claims against current code, tests, schemas, configuration and runtime behavior when needed. Do not silently assume undocumented behavior is absent.

When documentation and implementation disagree:
1. Record the exact map section and code/test evidence in conflict.
2. Distinguish current implemented behavior from intended contract; neither automatically proves the other.
3. Flag the potential map defect and determine whether the task requires a contract decision.
4. Do not silently rewrite code or map to eliminate disagreement.

Label important claims precisely:
- **Documented:** stated by the feature map or another document.
- **Code-confirmed:** supported by inspected current implementation.
- **Test-confirmed:** relevant tests actually executed and passed; merely finding a test is not confirmation.
- **Runtime-verified:** behavior observed in an executed environment.
- **Unverified:** insufficient or unavailable evidence.

Cite paths, symbols, test names and relevant lines where feasible. Never describe documented-only behavior as verified. If a test cannot run, say so.

## When you review a diff or PR

Read and follow `.agents/feature-map/VERIFYING.md` step by step when available. If absent or incomplete, use the minimum review standard below and report the missing guidance:

1. State the intended behavior and the modified product surface.
2. Identify changed and potentially affected components, including indirect and cross-cutting contracts.
3. Check changed implementation against map claims, actual callers, schemas, config and existing tests.
4. Look for regressions, missing tests and undocumented behavior changes.
5. Separate **confirmed defects** (with concrete evidence) from **possible risks** (with verification gaps).
6. Report checks actually performed, tests run and their results, and what remains unverified.

This is feature-map-guided impact review, not a replacement for dedicated security, code-review or test-specialist workflows.

## Keep the map true

At turn end, a Stop hook **may** present an editing brief. Do not assume the hook exists, ran, or always blocks. If it presents a brief:
1. Read the brief and its summary.
2. Inspect **only** named sections and keys citing the changed code, expanding scope solely when necessary to resolve a concrete inconsistency.
3. Read and answer the **Editing judgment** questions in `.agents/feature-map/README.md`.
4. Decide whether a focused update is warranted. **No update** is a valid, normal outcome when evidence does not justify a change.
5. If editing is authorized and needed, change only affected map content, verify references/links and consistency with code, and report exact paths updated.
6. If the hook repeats or its instructions conflict, do not enter an unbounded rewrite loop; report the conflict and follow verified repository guidance.

The full rules are in README's **Keeping the map true** section. If the README, Stop hook or editing brief is missing, do not fabricate its instructions. State the limitation. Never claim the map was updated unless files were actually modified and checked.

## Completion report

Summarize: mapped component(s) and mapping confidence; behavior/contract evidence; direct and indirect impact; verified versus unverified claims; tests run and gaps; map discrepancies; and any focused map updates or reason for no update. For a review, prioritize concrete defects and risks. For an explanation, avoid suggesting code changes unless asked.

## Release validation

Before treating this skill as repository-validated, confirm the existence and contents of `INDEX.md`, `CROSS-CUTTING.md`, `PATHS.md`, `GLOSSARY.md`, `VERIFYING.md`, `README.md`, relevant component documents and the Stop hook implementation. Check their instructions for consistency with this skill. Validate at least one mapped path, one unmapped path, one cross-component change and one hook editing judgment against a real Onyx checkout. Mark any scenario **Not run** until executed; reviewing this specification alone is not runtime validation.
