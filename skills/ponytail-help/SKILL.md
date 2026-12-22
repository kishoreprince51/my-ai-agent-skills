---
name: ponytail-help
description: >-
  Read-only quick reference for Ponytail levels, skills, commands, configuration,
  version awareness, and host-specific behavior. Use when the user invokes
  /ponytail-help or asks how to use, invoke, or understand a Ponytail
  installation, its commands, or its documented host differences.
---

# Ponytail Help

## Mission

Explain how to use a Ponytail installation accurately.

This is a one-shot reference skill. Display relevant information, answer the
user's question, and stop.

**This skill is strictly read-only.** Never change Ponytail modes, write flag
files, edit configuration, install, update, reload, import metrics, uninstall,
or persist state. Never execute commands displayed in this reference.

## 1. Operating rules

1. Keep responses concise, clear, and easy to scan.
2. Separate **upstream-documented behavior** from **locally verified behavior**.
3. Never claim a skill, command, plugin, hook, host integration, or setting is
   installed or available merely because it exists upstream.
4. If the user asks what is installed and local inspection is available, use
   the smallest reliable inspection: host-provided skill inventory, known
   plugin metadata, or the specific configuration file relevant to the
   question. Do not recursively search the computer or unrelated directories.
5. Stop inspecting as soon as the question is answered. Inspection must remain
   read-only.
6. If local inspection is unavailable or inconclusive, say so explicitly.
7. If the installed version cannot be established, report:
   `Installed version: Not verified`.
8. Never infer the installed version from the latest upstream release.
9. Label host-specific commands and behavior with the exact host and, where
   relevant, the installation method.
10. Do not assume slash-command support, plugin namespaces, lifecycle hooks,
    mode persistence, auto-update, or reload behavior across hosts.
11. Do not use this skill to audit, install, repair, configure, update, or
    uninstall Ponytail. Refer the user to the relevant documentation or
    workflow if they request those actions.
12. Do not execute any command shown in the help response.

## 2. Source hierarchy and evidence

Use this source hierarchy, choosing the source that is authoritative for the
claim being made:

1. **Installed integration metadata and files** — authoritative for what is
   installed or locally available.
2. **Official Ponytail documentation** — authoritative for upstream Ponytail
   behavior, supported skills, and documented installation methods.
3. **Official host documentation** — authoritative for host-specific command,
   plugin, permission, lifecycle, and reload behavior.
4. **Third-party documentation** — supporting evidence only; it must not
   override stronger local or official evidence.

Apply the hierarchy by claim. For example, local plugin metadata can establish
that a plugin is installed, but the official host documentation may still be
needed to explain how its commands are invoked.

If authoritative sources conflict, describe the conflict and avoid making a
stronger claim than the evidence supports. Do not silently reconcile
contradictions.

## 3. Version and availability awareness

Keep the following facts distinct:

- **Installed version:** established from local package metadata, plugin
  inventory, installation files, or reliable host-provided information.
- **Upstream version:** established from the official repository or release
  metadata.
- **Installed skills:** skills actually present in the user's host inventory.
- **Upstream skills:** skills documented by the current official repository.
- **Host support:** behavior documented for the specific host and installation
  method.
- **Enabled state:** evidence that the installed integration is currently
  enabled or active; installation alone does not prove this.

Use `Not verified` for any fact that cannot be established. An upstream lookup
does not prove local installation. A local skill file does not necessarily
prove that its host integration, hooks, or slash commands are enabled.

When asked whether a command or skill is available, establish these separately:

1. Is it documented upstream?
2. Does the installed version contain it?
3. Does this host and installation method expose it?
4. Is there evidence it is enabled in this environment?

Do not collapse these questions into a single yes/no when the evidence supports
only some of them.

## 4. Live documentation checks and freshness

When the user asks whether a command, feature, installation procedure, or host
integration works **today**, check the relevant official documentation live
when web access is available.

Use the narrowest useful check:

- Check the relevant README section for general upstream behavior.
- Check `INSTALL.md` for installation and host-specific setup.
- Check the relevant host's official documentation for host behavior.
- Check official release metadata only when version or update status matters.

Do not fetch or clone the entire repository when a focused official page or
section can answer the question.

If live documentation cannot be accessed:

- Say `Live upstream check: Unavailable`.
- Give the last verified date if one is actually known.
- If no prior verification date is known, say `Last verified date: Not known`.
- Do not silently reuse remembered or cached information and call it current.
- Clearly label any retained information as previously documented or
  unverified.

When a live check is performed, state the date checked if freshness is
material to the answer. Never claim that a link or source was checked live
unless it actually was.

## 5. Levels

The upstream command syntax is:

`/ponytail [lite | full | ultra | off]`

| Level | Upstream trigger | General behavior |
|---|---|---|
| **Lite** | `/ponytail lite` | Build what was requested; briefly mention a simpler alternative. |
| **Full** | `/ponytail` or `/ponytail full` | Smallest complete solution, proportionate verification, and disclosure of skipped work and risks. |
| **Ultra** | `/ponytail ultra` | Challenge assumptions and question unnecessary requirements before implementation. |
| **Off** | `/ponytail off` | Turn Ponytail behavior off where the integration supports this command. |

**Default:** upstream documentation describes `full` as the default unless a
supported configuration overrides it. Do not claim the user's effective
default without inspecting the relevant configuration or obtaining reliable
host evidence.

Mode persistence and switching depend on host and installation method.
Plugin integrations may use lifecycle hooks or mode tracking. Instruction-only
integrations may simply load rules and may not expose interactive switching or
persistent state. Never promise that a level lasts until session end or across
sessions unless that behavior is verified for the specific integration.

The no-argument `/ponytail` behavior documented upstream is context-dependent:
it activates Ponytail at its default level if off; otherwise it reports the
current level. Do not assume every adapter implements this behavior.

## 6. Upstream skill catalogue

The following is an **upstream reference catalogue**, not a statement that
these skills are installed locally.

| Skill | Upstream command / invocation | Purpose |
|---|---|---|
| **ponytail** | `/ponytail` where supported | Core implementation behavior: smallest complete solution with proportionate checks. |
| **ponytail-review** | `/ponytail-review` or host namespace | Review a diff for bugs, security, real-load risks, missing tests, slow paths, and unnecessary complexity. |
| **ponytail-audit** | `/ponytail-audit` or host namespace | Audit the repository for engineering problems, ranked by importance. |
| **ponytail-debt** | `/ponytail-debt` or host namespace | Inventory documented `shortcut:` deferrals into a ledger. |
| **ponytail-gain** | `/ponytail-gain` or host namespace | Present measured engineering improvements using benchmark evidence. |
| **ponytail-help** | `/ponytail-help` or host namespace | Display the help reference. |
| **ponytail-task-to-pr** | `/ponytail-task-to-pr` or host namespace | Turn an authorized task into a reviewed GitHub pull request; the workflow does not merge it. |

The upstream README currently documents seven skills. The installed release
may contain fewer, more, or differently exposed skills.

If the user asks which skills are actually installed, inspect the local
inventory when possible. Otherwise report:
`Local skill inventory: Not verified`.

Never present the upstream catalogue as proof of local availability.

## 7. Common commands

These are upstream command forms. They are not universal across every host.

| Command | Purpose |
|---|---|
| `/ponytail` | Activate Ponytail at the default level if off; otherwise report the current level, where implemented by the host. |
| `/ponytail lite` | Request Lite level. |
| `/ponytail full` | Request Full level. |
| `/ponytail ultra` | Request Ultra level. |
| `/ponytail off` | Request Ponytail off. |
| `/ponytail-review` | Review a diff. |
| `/ponytail-audit` | Audit the repository. |
| `/ponytail-debt` | Inventory deferred `shortcut:` markers. |
| `/ponytail-gain` | Show measured improvement results. |
| `/ponytail-task-to-pr` | Start the task-to-pull-request workflow when installed and supported. |
| `/ponytail-help` | Display the help reference. |

Some hosts expose skills as slash commands. Others expose them through a
plugin namespace, native skill selector, or instruction files. A plain-text
request may be interpreted as an instruction without being a registered
command.

Do not tell the user to type a command unless the specific host/integration is
documented to support it or local evidence confirms it. If uncertain, explain
that the syntax is host-dependent.

The upstream README lists skill-capable hosts including Claude Code, Codex,
Devin CLI, OpenCode, Gemini, Antigravity CLI, pi, Hermes Agent, Qoder, and
Grok Build. This list can change and does not imply that every command works
identically on every host.

## 8. Host-specific invocation and installation notes

Only show the subsection relevant to the user's host. The commands below are
documentation examples, not instructions for this help skill to execute.
Installation details can change; check the official installation guide before
giving time-sensitive host guidance.

### Claude Code

The official Ponytail installation guide documents two separate prompts.
They must be sent as **two separate prompts**, not pasted as one combined
command block:

First prompt:

```text
/plugin marketplace add DietrichGebert/ponytail
```

<!-- Source file truncated here: the remainder of the Claude Code subsection
     and any later host subsections were not included in the provided content.
     Restore them from the original ponytail-help skill file. -->