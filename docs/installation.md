# Installation Guide

## Full Library

Clone the repository and copy the skills you need into your agent's skills directory.

```bash
git clone https://github.com/kishoreprince51/my-ai-agent-skills.git
cp -r my-ai-agent-skills/skills/* <your-agent-skills-directory>/
```

## Single Skill

Copy one skill directory.

```bash
cp -r my-ai-agent-skills/skills/<skill-name> <your-agent-skills-directory>/
```

## Platform Paths

| Platform | Skills Directory |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Cursor | `~/.cursor/skills/` |
| GitHub Copilot | `~/.copilot/skills/` |
| Gemini | `~/.gemini/skills/` |
| OpenClaw | `~/.openclaw/skills/` |

Platform-specific paths may vary by version. Check your tool's documentation.

## Updating

```bash
cd my-ai-agent-skills
git pull
```

Then re-copy the skills you use.

## Removing

Delete the skill directory from your agent's skills folder.

## Troubleshooting

- If a skill is not recognized, confirm it is in the correct skills directory.
- Confirm the directory contains a `SKILL.md` file.
- Restart your agent after installing new skills.
