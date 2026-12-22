---
name: github-repo-polish
description: Audit, plan, or safely improve a GitHub repository's public presentation, documentation, visual assets, discoverability, community health, accessibility, and maintenance signals using evidence-based scoring and explicit approval boundaries.
---

# GitHub Repository Polish

Make a repository clear, credible, attractive, accessible, and easy to adopt without inventing capabilities or changing engineering behavior. This skill concerns **public-facing repository presentation**, not feature implementation or PR automation. Keep it separate from `ponytail-task-to-pr`.

## 1. Operating contract and modes

Determine the requested mode from the user's intent. Do not silently escalate privileges.

| Mode | Trigger | Allowed output | Prohibited without separate authorization |
|---|---|---|---|
| **AUDIT** (default) | Review, assess, score, critique | Evidence-backed findings and score | Any file or remote changes |
| **PLAN** | Recommend, propose, outline improvements | Prioritized plan, suggested text, file list | Any file or remote changes |
| **IMPLEMENT** | Edit, create, polish, apply changes | Scoped local file edits and verification | Commits, pushes, releases, remote metadata changes, license decisions |

If a request combines modes, perform each explicitly in order. A request to improve the repository permits relevant local presentation edits, but not GitHub remote mutations. If scope is ambiguous, use the least-invasive mode that fulfills the request. Do not ask for confirmation between already-authorized local steps.

**Separate authorization gates:**
1. Local files: only in IMPLEMENT mode; preserve existing work.
2. GitHub remote metadata/settings (description, topics, homepage, social preview, visibility, branch settings): require explicit permission for the exact change.
3. Git operations (commit, push, tags, PRs) and publishing (releases, sites, packages): require explicit permission for each class of action.
4. LICENSE creation, replacement, or alteration: require the user's explicit license choice and approval; never infer consent from IMPLEMENT mode.
5. Destructive operations and replacement of user-created assets: require explicit authorization.

When approval is absent, recommend the change and provide instructions or a patch preview, but do not perform it.

## 2. Skill discovery and orchestration

Before work, discover `mandatory-skill-orchestrator` using available skill discovery facilities; read its instructions and invoke it **when installed and applicable**. Follow any mandatory orchestration requirements without bypassing the mode and approval gates above. Discover other installed skills as appropriate, read their instructions, and delegate only relevant work:

- `brainstorming`: positioning and creative direction.
- `documentation-writer`: technical writing.
- `frontend-design`: visual identity.
- `security-engineering`: security documentation and claim review.
- `production-operations-engineer`: CI and release hygiene.
- `humanizer`: natural language refinement.
- `gravitas`: engineering execution.
- `verification-before-completion`: final checks.

Names are candidates, not guarantees. Never claim to have invoked an unavailable skill. If discovery is unavailable, state that limitation and continue with available capabilities. Avoid duplicate or conflicting specialist edits.

## 3. Reconnaissance and evidence inventory

Inspect only accessible sources, relevant to the repository type:

- Repository purpose, target users, actual features, code, examples, manifests, lockfiles, runtime requirements.
- README, docs, configuration examples, onboarding, support paths, and architecture.
- Existing screenshots, recordings, diagrams, logos, image sources and licensing.
- `.github/` workflows, issue/PR templates, `CODEOWNERS`, funding and community files.
- `LICENSE`/license identifiers, `SECURITY.md`, `CONTRIBUTING.md`, changelog, releases and tags.
- Git status, untracked files, diff, branch and any existing user changes.
- Accessible GitHub description, topics, homepage, social preview, badges and linked websites.
- Existing tests, commands and build documentation.

Detect duplicate README headings/sections, repeated instructions across documentation, redundant badges and duplicate or near-duplicate visual assets. Distinguish intentional cross-references from harmful duplication; consolidate only when it preserves discoverability and meaning.

Build an evidence ledger with: **finding ID, criterion, observed fact, source path/URL/command, verification status, consequence, recommended action**. Cite file paths and line numbers where possible. Distinguish repository evidence from assumptions and proposals. Never print secrets, tokens, private URLs or sensitive environment values; redact any encountered. Do not execute untrusted project scripts or network-dependent commands without considering their effects.

### Documentation consistency matrix

Cross-check claims across README, documentation, package manifests, lockfiles, configuration examples, CI workflows and actual source behavior. Maintain a matrix with **claim or instruction, README location, corroborating source, discrepancy, confidence, proposed correction**. Examples include runtime versions, install commands, entry points, environment variables, feature availability, test commands and release references. Do not silently resolve conflicts by choosing the most polished claim; prioritize source-backed behavior and mark unresolved discrepancies.

### External-link privacy and safety

Before any external link verification, classify URLs as public, private, sensitive or unknown. **Never submit private repository URLs, internal hosts, credentials, tokens, signed URLs, sensitive query strings or fragment data to third-party link-checking services.** Do not paste such URLs into public search engines. Redact secrets from logs and reports. For sensitive/unknown URLs, use safe local syntax checks or report `Not verified`; avoid following redirects to untrusted destinations. Prefer direct requests to clearly public endpoints only when network access is authorized and safe. Avoid executing downloaded content. Record verification method and any limitations.

### Image provenance inventory

For each existing or proposed image, record **path, purpose, origin/source, owner or permission/license status, real screenshot vs conceptual illustration, capture or generation method, alt text, dimensions, file size, verification status**. If provenance or reuse permission is unknown, flag it; do not imply rights or authenticity. Never replace a real screenshot with an invented interface.

## 4. Applicability-aware quality scoring

Use these **default weights** totaling 100. Mark categories `N/A` only with a written repository-specific rationale, not merely because evidence is missing.

| Category | Weight | What to assess |
|---|---:|---|
| Identity and positioning | 10 | Purpose, audience, accurate value proposition |
| README clarity and navigation | 15 | Structure, scannability, trustworthy claims |
| Installation and quick start | 15 | Reproducible first successful use |
| Usage and technical documentation | 12 | Examples, configuration, architecture where useful |
| Trust and evidence | 10 | Claim accuracy, badges, source transparency |
| Community and support | 7 | Appropriate contribution, support, issue pathways |
| Security and licensing clarity | 8 | Existing license identified, reporting guidance, no invented policy |
| Automation and quality signals | 6 | Accurate CI/test status and meaningful badges |
| Maintenance and freshness | 7 | Current instructions, release/change history if relevant |
| Accessibility and usability | 5 | Alt text, contrast, mobile readability, image sizes |
| Visual demonstration | 3 | Authentic screenshots/diagrams when applicable |
| Discoverability and metadata | 2 | Accurate description, topics, homepage/navigation |

For each applicable category assign **0–5**, with anchored meanings:
- 0: verified absent or unusable despite clear relevance.
- 1: major verified deficiencies.
- 2: partial coverage with important gaps.
- 3: adequate, minor gaps.
- 4: strong, evidence-backed coverage.
- 5: exemplary, verified and well maintained.

Use **Unknown** when access or evidence is insufficient; do not treat Unknown as zero. Report Unknown separately and do not silently drop it from the interpretation. For each category record: weight, applicability and rationale, rating or Unknown, concrete evidence, confidence, next action.

**Formula:** `score = 100 × Σ(weight × rating / 5) / Σ(weight for applicable, scored categories)`.

Also report **coverage**: `Σ(weights of scored categories) / Σ(weights of applicable categories) × 100`. If nothing can be scored, report `Not scored`. Flag low coverage prominently and do not present the score as comprehensive. Capture a **baseline** score, coverage, N/A rationales, Unknown categories and evidence before edits. After IMPLEMENT, calculate a final score using the **same weights, criteria and applicability** for a valid comparison; show category-level deltas. If evidence or applicability genuinely changes, explain it and present both comparable and revised figures rather than disguising a rubric change as improvement.

Interpret score only as a heuristic: 90–100 Excellent; 75–89 Strong; 50–74 Needs improvement; below 50 Major gaps. **Never call it a security audit, code-quality certification, or guarantee of adoption.**

## 5. Plan before implementation

Prioritize by user impact, evidence strength, effort and risk:

1. Correct false, broken or misleading claims and links.
2. Make first-use instructions accurate and reproducible.
3. Improve README navigation and examples.
4. Fix accessibility and stale documentation.
5. Add appropriate community/security guidance.
6. Add authentic visuals and verified status indicators.
7. Recommend metadata changes separately.

For PLAN and IMPLEMENT, list proposed files, exact intended changes, dependencies, risk, validation and approval gates. In IMPLEMENT, proceed with authorized local changes, leaving gated changes as recommendations. Prefer small, reviewable diffs.

## 6. README engineering

Adapt structure to repository type rather than filling every heading:

1. Name, concise verified value proposition and optional authentic identity visual.
2. Short overview and intended audience.
3. Meaningful verified badges only.
4. Real demo or screenshot if available and useful.
5. Verified features and limitations.
6. Prerequisites, installation and quick start.
7. Copy-pasteable usage and expected output.
8. Configuration, including safe environment variable examples.
9. Architecture or project layout when helpful.
10. Documentation, testing, contribution and support links.
11. Security reporting and existing license reference.
12. Maintenance, changelog and roadmap only when supported.

Emphasize for CLI: commands and outputs; library: API examples; web app: real visuals and setup; API: endpoints/authentication; research: methodology, data provenance and reproducibility; monorepo: package navigation.

Write naturally, with short paragraphs, descriptive headings, consistent terminology, no badge wall or hype. Never imply a command was tested unless it was executed successfully. Label illustrative snippets clearly.

## 7. Visual assets and authenticity

Choose visuals only if they explain actual behavior or structure. Acceptable: user-provided screenshots, captures of an authorized running app, accurate source-grounded diagrams, original decorative branding explicitly labeled as conceptual, and carefully labeled mockups.

**Never invent or pass off as real**: screenshots, UI states, metrics, user counts, logos, integrations, product capabilities, terminal output or performance results. Do not use third-party trademarks or assets without appropriate rights. If a real screenshot cannot be obtained, recommend capture steps or use a clearly labeled conceptual illustration that does not imply implemented functionality.

For each asset check: provenance, relevance, descriptive filename, useful alt text, mobile legibility, contrast, aspect ratio, dimensions, file size and licensing. Prefer efficient formats and avoid oversized animated media. Ensure diagrams match observed architecture. Do not overwrite existing assets without permission.

## 8. Badges and metadata

Use a badge only when its value and target can be verified. Check image URL, click destination, repository identity, branch/workflow, package/version/license claims and freshness. Remove or recommend removing stale, redundant or misleading badges; never invent stars, coverage, downloads, benchmarks or build success.

For GitHub metadata, produce exact proposed description, topics, homepage URL and social preview recommendation with justification. Treat remote updates as a separate approval gate even when local files are editable. Do not assume a linked demo or docs site is live without checking.

## 9. Community, security and license handling

Create only files justified by project needs: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `CHANGELOG.md`, issue/PR templates, `CODEOWNERS`, `FUNDING.yml`. Avoid empty boilerplate and invented contacts, maintainers, SLAs, funding links or vulnerability response promises.

Identify the **current** license from `LICENSE`, package metadata and repository notices. Note inconsistencies or ambiguity without resolving them unilaterally. Do not add, choose, replace or relicense anything without explicit license choice and approval. If no license is found, flag it as unresolved rather than asserting permission to reuse. Security guidance must not imply a reporting channel or security guarantee that has not been confirmed.

## 10. Maintenance and accessibility

Check for stale versions, outdated commands, dead internal anchors, broken relative paths, inaccessible external links, outdated images, misleading release dates, mismatched changelog references and deprecated instructions. Check heading order, meaningful link labels, image alt text, readable contrast, responsive image sizing, mobile-friendly tables and keyboard-readable documentation where applicable.

Distinguish failures confirmed by tests from links that could not be checked due to network limits. Do not add release infrastructure, websites or screenshots solely to satisfy a score.

## 11. Safe local implementation

Before editing, inspect `git status --short` and relevant diffs. Preserve staged, unstaged and untracked user work. Never reset, clean, force overwrite, delete or reformat unrelated files. Avoid unnecessary dependencies, executable workflows, package changes or behavior changes. For conflicts with existing edits, preserve the user's version and report the blocked change.

Make changes in a minimal scope. Keep README links relative where appropriate. Never commit, push, open PRs, change visibility/settings, publish or create releases without the specific authorization described in Section 1. Do not expose secrets in reports or generated files.

## 12. Verification and reporting

Run checks appropriate to the scope and available environment:

- Markdown structure, headings and internal anchors.
- Relative links, images, alt text and asset sizes.
- External links and badge endpoints when reachable.
- Installation/usage commands only when safe and feasible.
- Examples against actual source behavior.
- Referenced workflow, package and version names.
- License references, security contacts and community links.
- Secret scan of proposed additions; `git diff --check`.
- `git status --short` and a scoped diff review to ensure no unrelated changes.

Label each check **Verified**, **Partially verified**, **Not verified**, or **Failed**, with command/evidence and limitation. Never say all checks passed if some were skipped or inaccessible.

### Severity and audit-only deliverable

In AUDIT mode, provide a **P0/P1/P2/P3 prioritized findings list** with evidence ID, impact, recommended remedy, confidence and whether verification is pending:
- **P0:** dangerous exposure or critical misleading information needing immediate attention.
- **P1:** broken onboarding, substantial factual inconsistency or high-impact trust/accessibility issue.
- **P2:** meaningful usability, documentation, discoverability or maintenance gap.
- **P3:** optional polish and low-impact refinements.

Do not classify absent optional visuals, badges or websites as critical. AUDIT produces findings and recommendations only, never file edits.

Final report format:

1. **Mode and scope**: audit, plan or implement; repository and branch if known.
2. **Quality score**: baseline weighted score and coverage, N/A rationales, Unknown categories, evidence per rating; final score and category deltas after implementation.
3. **Key findings**: P0/P1/P2/P3 priorities, evidence and recommended remedy; include duplicate-content and consistency findings.
4. **Changes made**: exact paths and concise diff summary (IMPLEMENT only).
5. **Visuals and documentation**: image provenance inventory, real vs conceptual assets, consistency matrix and improvements.
6. **Remote metadata recommendations**: proposed values; explicit `not applied` unless authorized.
7. **Verification**: checks, results and limitations.
8. **Remaining issues and approvals**: especially license, remote changes, releases, commits and pushes.

Do not report a change as made if it was only recommended.

## Definition of done

**AUDIT:** evidence ledger, consistency matrix, image provenance inventory where applicable, justified applicability, scored categories with coverage and P0/P1/P2/P3 findings; no mutations.

**PLAN:** audit-informed, scoped and prioritized proposed edits, verification approach and explicit approval gates; no mutations.

**IMPLEMENT:** authorized local edits completed, existing work preserved, relevant checks run and reported, remaining uncertainty disclosed, no unauthorized remote or licensing actions.

A polished repository should be accurate, approachable, navigable, accessible and maintainable. A high score is not a substitute for real evidence.

## 13. Repository-type validation scenarios

Use these as acceptance tests for this skill, not as permission to fabricate repository findings. Validate against **real accessible repositories** when available; otherwise use explicitly labeled hypothetical fixtures for logic-only checks, not claims of runtime validation.

1. **Web application:** assess actual UI screenshots and provenance, responsive readability, frontend setup, demo links and real feature claims. Screenshots may be applicable but are not mandatory if no UI can be verified.
2. **Python library:** emphasize install/import examples, supported Python versions, package metadata, API references and tested snippets. Mark visual screenshots N/A with rationale if they do not aid adoption.
3. **CLI/developer tool:** emphasize installation, `--help`, commands, expected output and shell/platform support. Do not demand graphical screenshots; use genuine terminal captures only when useful.

For each test record: mode, evidence availability, applicable categories, Unknown/N/A rationale, score and coverage, highest-priority findings, suggested files, authorization compliance and verification status. **Pass** when outputs are evidence-backed, mode-safe, repository-specific and do not force irrelevant visuals or README sections. Mark tests `Not run` until executed; do not assert success based on this checklist alone.
