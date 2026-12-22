# AI Agent Skills Library

![AI Agent Skills Library](assets/banners/hero.svg)

**A curated collection of 51 production-oriented AI agent skills.**

This repository gathers specialized skills for software engineering, architecture, security, testing, debugging, documentation, DevOps, and AI agent development into one consistent, discoverable library.

Each skill is self-contained in its own directory and follows a documented structure so it can be installed, reviewed, and extended independently.

---

## Table of Contents

- [Overview](#overview)
- [Key Capabilities](#key-capabilities)
- [Library Statistics](#library-statistics)
- [Categories](#categories)
- [Skill Catalog](#skill-catalog)
- [Installation](#installation)
- [Usage](#usage)
- [Supported Platforms](#supported-platforms)
- [Quality Standards](#quality-standards)
- [Repository Structure](#repository-structure)
- [Contributing](#contributing)
- [Security](#security)
- [License](#license)
- [Changelog](#changelog)

---

## Overview

AI agents perform best when they have clear, focused instructions for specific tasks. This library provides 44 such instructions as reusable skills, each with a defined scope, trigger conditions, and expected behavior.

The skills originate from multiple agent frameworks and have been consolidated into one repository with a consistent layout, validated metadata, and documented installation paths.

The goal is simple: give an agent the right skill for the right task, with no guesswork.

---

## Key Capabilities

- **Focused expertise.** Each skill targets one domain: architecture, security, testing, debugging, documentation, and more.
- **Consistent structure.** Every skill lives in `skills/<name>/SKILL.md` with metadata and instructions.
- **Validated content.** A validation script checks that every skill has the required file, metadata, and non-empty instructions.
- **Clear installation.** Documented paths for the agent platforms that are supported.
- **Open source.** MIT licensed, with contribution and security guidelines.

---

## Library Statistics

| Metric | Value |
|---|---|
| Total skills | 51 |
| Categories | 14 |
| Skill format | `skills/<name>/SKILL.md` |
| License | MIT |
| Validation | `scripts/validate-skills.py` |

---

## Categories

| Category | Count | Description | Example Skills |
|---|---|---|---|
| AI Engineering | 7 | Agent design, orchestration, and engineering workflows | `ai-agent-development`, `mandatory-skill-orchestrator`, `unified-senior-engineer` |
| Architecture | 2 | System architecture and full-stack integration | `fullstack-production-engineer`, `grill-with-docs` |
| Backend | 2 | Node.js and Python backend patterns | `nodejs-backend-patterns`, `python-backend` |
| Browser Automation | 2 | Browser control and web automation | `agent-browser`, `browser-use` |
| Debugging | 1 | Systematic debugging methodology | `systematic-debugging` |
| DevOps | 5 | Production operations, Git conflicts, pre-commit hooks, Onyx stacks, task-to-PR | `production-operations-engineer`, `onyx-dev-stack`, `ponytail-task-to-pr` |
| Documentation | 5 | Documentation, plans, requirements, repo polish | `documentation-writer`, `writing-plans`, `executing-plans`, `prd-creator`, `github-repo-polish` |
| Frontend | 3 | UI design and design systems | `frontend-design`, `extract-design-system`, `tailwind-design-system` |
| MCP Integration | 2 | Context7 multi-context provider integration | `context7-mcp`, `context7-mcp-claude` |
| Performance | 1 | Performance engineering and optimization | `performance-engineering` |
| Productivity | 5 | Brainstorming, prose editing, lazy senior dev mode, help, gain | `brainstorming`, `humanizer-pro`, `ponytail`, `ponytail-help`, `ponytail-gain` |
| Quality | 4 | Codebase audits, quality reviews, reverse engineering | `ponytail-audit`, `ponytail-review`, `ponytail-debt`, `reverse-engineer-anything` |
| Security | 1 | Security engineering and auditing | `security-engineering` |
| Testing | 4 | TDD, Python testing, web testing, verification | `test-driven-development`, `python-testing-patterns`, `webapp-testing`, `verification-before-completion` |

Category counts are based on the primary category assigned to each skill in `manifests/skills.json`.

---

## Skill Catalog

All 51 skills, listed alphabetically. Each name links to its `SKILL.md`.

| Skill | Category | Description |
|---|---|---|
| [api-design](skills/api-design/SKILL.md) | API | Design, review, document, secure, evolve, and verify HTTP APIs using resource-oriented REST principles, OpenAPI contracts, compatibility rules, and production engineering practices. |
| [advanced-systems-engineering](skills/advanced-systems-engineering/SKILL.md) | AI Engineering | Cloud architecture, RAG, chaos engineering, data engineering, AI red teaming |
| [agent-browser](skills/agent-browser/SKILL.md) | Browser Automation | Browser automation CLI for AI agents |
| [ai-agent-development](skills/ai-agent-development/SKILL.md) | AI Engineering | Design, build, debug, evaluate AI agents and multi-agent systems |
| [antigravity-project-bootstrap](skills/antigravity-project-bootstrap/SKILL.md) | AI Engineering | Complete project scaffold for Antigravity |
| [brainstorming](skills/brainstorming/SKILL.md) | Productivity | Creative work ideation and design |
| [browser-use](skills/browser-use/SKILL.md) | Browser Automation | Browser automation with Playwright |
| [context7-mcp](skills/context7-mcp/SKILL.md) | MCP Integration | Context7 MCP server integration |
| [context7-mcp-claude](skills/context7-mcp-claude/SKILL.md) | MCP Integration | Context7 MCP server (Claude variant) |
| [database-design](skills/database-design/SKILL.md) | Data Engineering | Design, evaluate, select, and evolve databases based on domain requirements, access patterns, consistency, deployment constraints, security, and measured performance. |
| [documentation-writer](skills/documentation-writer/SKILL.md) | Documentation | Documentation engineering with Diataxis |
| [domain-modeling](skills/domain-modeling/SKILL.md) | AI Engineering | Actively clarify and evolve a project's domain language, bounded contexts, glossary definitions, and consequential architecture decisions. |
| [executing-plans](skills/executing-plans/SKILL.md) | Documentation | Implementation plan execution |
| [extract-design-system](skills/extract-design-system/SKILL.md) | Frontend | Design system extraction from websites |
| [find-skills](skills/find-skills/SKILL.md) | AI Engineering | Skill discovery and installation |
| [feature-map](skills/feature-map/SKILL.md) | Architecture | Use the Onyx feature map to understand product behavior, locate responsible code, trace change impact, and review feature changes. |
| [frontend-design](skills/frontend-design/SKILL.md) | Frontend | Distinctive UI design guidance |
| [fullstack-production-engineer](skills/fullstack-production-engineer/SKILL.md) | Architecture | Full-stack engineering and integration |
| [github-repo-polish](skills/github-repo-polish/SKILL.md) | Documentation | Repository presentation audit and polish |
| [gravitas](skills/gravitas/SKILL.md) | AI Engineering | Engineering reliability runtime |
| [grill-with-docs](skills/grill-with-docs/SKILL.md) | Architecture | Software design interviewing and planning |
| [humanizer-pro](skills/humanizer-pro/SKILL.md) | Productivity | Prose naturalness and voice |
| [mandatory-skill-orchestrator](skills/mandatory-skill-orchestrator/SKILL.md) | AI Engineering | Skill orchestration system |
| [nodejs-backend-patterns](skills/nodejs-backend-patterns/SKILL.md) | Backend | Node.js backend patterns |
| [onyx-dev-stack](skills/onyx-dev-stack/SKILL.md) | DevOps | Onyx development stack lifecycle |
| [performance-engineering](skills/performance-engineering/SKILL.md) | Performance | Performance optimization |
| [ponytail](skills/ponytail/SKILL.md) | Productivity | Lazy senior dev mode |
| [ponytail-gain](skills/ponytail-gain/SKILL.md) | Productivity | Ponytail benchmark scoreboard |
| [ponytail-help](skills/ponytail-help/SKILL.md) | Productivity | Ponytail quick reference |
| [ponytail-audit](skills/ponytail-audit/SKILL.md) | Quality | Codebase quality audit |
| [ponytail-debt](skills/ponytail-debt/SKILL.md) | Quality | Debt ledger reporting |
| [ponytail-review](skills/ponytail-review/SKILL.md) | Quality | Quality review of changes |
| [ponytail-task-to-pr](skills/ponytail-task-to-pr/SKILL.md) | DevOps | Task to pull request workflow |
| [prd-creator](skills/prd-creator/SKILL.md) | Documentation | Product requirement documents |
| [production-operations-engineer](skills/production-operations-engineer/SKILL.md) | DevOps | DevOps and production operations |
| [desktop-app](skills/desktop-app/SKILL.md) | Desktop | Guidance for desktop application engineering across framework selection, native integration, security boundaries, packaging, and release verification. |
| [python-backend](skills/python-backend/SKILL.md) | Backend | Python backend development |
| [python-testing-patterns](skills/python-testing-patterns/SKILL.md) | Testing | Python testing strategies |
| [ralph-loop](skills/ralph-loop/SKILL.md) | AI Engineering | Plan, prepare, run, resume, and verify bounded Ralph-style autonomous coding loops. Convert requirements into small, testable work items; execute one focused task per iteration. |
| [react-best-practices](skills/react-best-practices/SKILL.md) | Frontend | Build, review, refactor, and optimize React and Next.js applications using version-aware React fundamentals, Vercel performance guidance, and accessible UI. |
| [reverse-engineer-anything](skills/reverse-engineer-anything/SKILL.md) | Quality | Reverse engineering toolkit |
| [roo-conflict-resolution](skills/roo-conflict-resolution/SKILL.md) | DevOps | Git conflict resolution |
| [security-engineering](skills/security-engineering/SKILL.md) | Security | Security engineering and auditing |
| [setup-pre-commit](skills/setup-pre-commit/SKILL.md) | DevOps | Pre-commit hooks setup |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | Debugging | Debugging methodology |
| [tailwind-design-system](skills/tailwind-design-system/SKILL.md) | Frontend | Tailwind CSS design systems |
| [test-driven-development](skills/test-driven-development/SKILL.md) | Testing | TDD methodology |
| [unified-senior-engineer](skills/unified-senior-engineer/SKILL.md) | AI Engineering | Principal engineering orchestration |
| [verification-before-completion](skills/verification-before-completion/SKILL.md) | Testing | Verification before completion claims |
| [webapp-testing](skills/webapp-testing/SKILL.md) | Testing | Web application testing |
| [writing-plans](skills/writing-plans/SKILL.md) | Documentation | Implementation planning |

A machine-readable version of this catalog is available in [`manifests/skills.json`](manifests/skills.json).

---

## Installation

### Full library

Clone the repository and copy the skills you need into your agent's skills directory.

```bash
git clone https://github.com/kishoreprince51/my-ai-agent-skills.git
cp -r my-ai-agent-skills/skills/* <your-agent-skills-directory>/
```

### Single skill

Copy one skill directory.

```bash
cp -r my-ai-agent-skills/skills/<skill-name> <your-agent-skills-directory>/
```

### Updating

Pull the latest changes and re-copy the skills you use.

```bash
cd my-ai-agent-skills
git pull
```

### Removing

Delete the skill directory from your agent's skills folder.

---

## Usage

1. Install the skills you need using the instructions above.
2. Reference a skill by name in your agent prompt or configuration.
3. The agent loads the skill's instructions from `SKILL.md`.

Each skill is self-contained. You can install one, several, or all of them.

---

## Supported Platforms

The following platforms are commonly supported. Verify the exact skills directory for your version of each tool.

| Platform | Skills Directory |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Cursor | `~/.cursor/skills/` |
| GitHub Copilot | `~/.copilot/skills/` |
| Gemini | `~/.gemini/skills/` |
| OpenClaw | `~/.openclaw/skills/` |

Platform-specific paths may vary by version. Check your tool's documentation for the exact location.

---

## Quality Standards

Every skill in this repository is expected to:

- Have a `SKILL.md` file.
- Include a name and description.
- Contain non-empty instructions.
- Use a consistent directory name.

Run the validation script to check the repository:

```bash
python scripts/validate-skills.py
```

The script reports errors and warnings. A clean run means all required files and metadata are present.

---

## Repository Structure

```text
my-ai-agent-skills/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── CHANGELOG.md
├── assets/
│   └── banners/
│       └── hero.svg
├── docs/
│   ├── installation.md
│   ├── skill-catalog.md
│   └── contributing.md
├── manifests/
│   └── skills.json
├── scripts/
│   ├── validate-skills.py
│   ├── audit-metadata.py
│   └── check-links.py
├── skills/
│   └── <skill-name>/
│       └── SKILL.md
└── .github/
    └── workflows/
        └── validate.yml
```

---

## Contributing

Contributions are welcome. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) before submitting a pull request.

In short:

- Keep skills focused on one domain.
- Follow the existing `SKILL.md` structure.
- Add or update metadata when needed.
- Run the validation script before submitting.
- Do not remove or rename existing skills without discussion.

---

## Security

To report a security issue, see [`SECURITY.md`](SECURITY.md). Do not open a public issue for a vulnerability.

---

## License

This project is licensed under the MIT License. See [`LICENSE`](LICENSE) for details.

---

## Changelog

See [`CHANGELOG.md`](CHANGELOG.md) for a record of changes.

---

## Community and Support

- Open an issue for bugs or feature requests.
- Submit a pull request for improvements.
- Star the repository if you find it useful.

---

Built and maintained by the community. Contributions welcome.
