---
name: domain-modeling
description: Actively clarify and evolve a project's domain language, bounded contexts, glossary definitions, and consequential architecture decisions. Use when terminology or business rules are being designed or changed, not merely when reading an existing glossary.
---

# Domain Modeling

Actively sharpen the domain model during design: challenge ambiguous terms, explore edge cases, identify bounded-context boundaries, compare business intent with implementation, and document **agreed** definitions and decisions. Reading `GLOSSARY.md` for vocabulary alone does not trigger this skill.

## 1. Discover the domain and its contexts

Do not infer the number of bounded contexts from folder layout. Inspect existing `GLOSSARY.md`, `GLOSSARY-MAP.md`, domain documentation, relevant code and tests. Identify candidate boundaries from business capabilities, distinct terminology, ownership, lifecycle rules and integration contracts, not just modules or directories.

Use a root `GLOSSARY.md` for genuinely shared vocabulary. Where separate contexts need different vocabularies, follow an existing `GLOSSARY-MAP.md` or propose one when justified. Do not create separate contexts merely because the repository has multiple folders. A term can legitimately differ across contexts: always identify the context before correcting it, and record the relationship rather than forcing one universal meaning.

Create documentation lazily, only after there is an agreed definition or justified decision to record. Follow repository conventions first. Inspect `GLOSSARY-FORMAT.md` and `ADR-FORMAT.md` if present; if missing, report that and use an existing local example or a simple clearly labeled format rather than pretending a template was verified.

## 2. Evidence and domain truth

Classify relevant claims explicitly:

- **Business-confirmed:** an authorized domain decision-maker explicitly confirmed the intended rule.
- **User-stated:** described by the user but not independently established as the authoritative business rule.
- **Code-observed:** supported by inspected current implementation.
- **Test-observed:** demonstrated by a relevant test actually executed and checked.
- **Inferred:** plausible interpretation still needing confirmation.
- **Proposed:** candidate terminology, rule or design, not yet accepted.

Do not assume that the current user is the authoritative business decision-maker merely because they requested the change. Establish decision authority through explicit instructions, documented project governance, or confirmed ownership. If authority cannot be established, classify the decision as **User-stated** or **Proposed**, not **Business-confirmed**.

A passing test confirms only behavior exercised under its execution conditions. It does not independently establish business correctness or stakeholder approval. If tests encode a disputed rule, report the conflict instead of treating the test as authoritative.

Code and tests reveal implemented behavior, not necessarily intended business behavior. Do not silently choose implementation over stakeholder intent, or vice versa. Record the precise conflict, its evidence and the unresolved decision. Never describe a hypothetical scenario as an actual business requirement.

## 3. Challenge and sharpen language

When a term conflicts with an existing glossary definition, name the context and explain the conflict with a concrete example. When language is vague or overloaded, propose a precise term and distinguish it from nearby concepts. Do not impose a new canonical term until the responsible stakeholder agrees. If context or authority is unclear, keep the term provisional rather than rewriting the glossary.

Examples of useful probes: Can a customer own multiple accounts? Can an order be partly cancelled? Does “active” refer to payment status, user access, or workflow state? These are **hypothetical probes**, not claims about the project's rules.

## 4. Stress-test relationships and boundaries

Invent explicitly labeled edge-case scenarios to reveal lifecycle transitions, invariants, roles, permissions, event timing, cross-context translation and failure cases. Ask what the business intends, and cross-check answers against code, schemas and tests where accessible. Distinguish confirmed requirements from discovered implementation gaps. Do not add invented scenarios as settled rules. Do not introduce new entities, aggregates, events, bounded contexts or relationships solely because a hypothetical scenario is imaginable. Require evidence of an actual business need or an explicitly accepted design decision.

## 5. Keep domain and technical language separate

A glossary defines business concepts, roles, events, states, relationships and business rules in domain language. It is **not** a specification, scratchpad, database schema, API reference or implementation log. Do not add tables, framework classes, endpoints, libraries or infrastructure details as domain definitions unless they independently represent business concepts. Keep technical design decisions in ADRs only when they meet the decision criteria.

## 6. Update GLOSSARY.md only on agreement

When a domain term has been **explicitly agreed by an appropriate decision-maker**, its meaning is sufficiently clear, and local file edits are within the user's authorized task, update the **relevant context's** `GLOSSARY.md` promptly using `GLOSSARY-FORMAT.md` if available. Do not batch settled definitions unnecessarily.

Never promote a proposal, hypothetical, code observation, unresolved disagreement or provisional acceptance to a canonical definition. Record unresolved questions in task notes or a clearly labeled proposal outside the canonical glossary. If approval or authority is missing, present the proposed wording without modifying the canonical glossary. Preserve unrelated user edits; verify the final definition against the agreed meaning and its context.

## 7. ADRs are rare and decision-owned

Offer or create an ADR only when **all three** are true:
1. **Hard to reverse:** changing the choice later has meaningful cost.
2. **Surprising without context:** future maintainers would reasonably ask why.
3. **Real trade-off:** meaningful alternatives were evaluated and one was chosen for specific reasons.

Before marking an ADR **Accepted**, verify the responsible decision-maker actually approved the choice. If unresolved, a **Proposed** ADR may be useful, but label it clearly and do not imply approval. Never invent alternatives, stakeholder agreement, consequences or rationale. Follow `ADR-FORMAT.md` and existing numbering/location conventions when available. System-wide decisions belong in system-wide ADRs; context-specific decisions belong with their context when the repository follows that convention.

## 8. Coordination with feature-map

Use `feature-map` to locate existing Onyx product surfaces, code owners, dependencies and change impacts when that skill is available and relevant. `domain-modeling` owns clarification of business concepts, context boundaries, agreed glossary language and approved domain/architecture decisions. Neither skill should silently overwrite the other's documentation. When both skills are available, use this order: (1) locate the feature and trace dependencies; (2) identify any changed business concept or contract; (3) resolve terminology and rule ambiguity; (4) establish approval for consequential decisions; (5) update only justified glossary, ADR and feature-map content; (6) verify implementation/documentation consistency. Do not duplicate documentation ownership.

## 9. Completion and verification

Report: contexts examined; terms proposed, agreed or disputed; evidence classification and code/test discrepancies; scenarios used as probes; glossary/ADR files changed (if any); decision-maker approval status; unresolved questions; and checks performed. Never claim a glossary or ADR was updated unless the file was actually changed and reviewed. If repository conventions, format files or stakeholder authority could not be verified, state that limitation.

**Release validation:** Test this skill against a real repository with (a) an agreed term, (b) an unresolved term, (c) conflicting context-specific meanings, (d) code-versus-business disagreement and (e) an ADR proposal awaiting approval. Mark scenarios `Not run` until executed; specification review is not runtime validation.
