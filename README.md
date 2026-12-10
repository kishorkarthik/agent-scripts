# agent-scripts

Reusable scripts, skills and workflows for Karthik's local workspace.

## Architecture

| Directory    | Purpose                                |
| ------------ | -------------------------------------- |
| `scripts/`   | executable, dependency-light utilities.|
| `skills/`    | Reusable capabilities and instructions |
| `adapters/`  | Tool-specific configurations           |

## Skills

Skills are maintained in `skills/`. Each `skills/<name>/SKILL.md` contains YAML front matter defining its name and description:

```yaml
---
name: skill-name
description: "Short description of the skill and when to use it."
---
```

Register skills globally for Claude Code and other compatible agents:

```bash
./scripts/register-skills.sh
```

The script discovers available skills and creates symlinks in `~/.claude/skills/` and `~/.agents/skills/`. Run it again whenever a skill is added.

## DuckDuckGo MCP

Requires `uv` and Claude Code.

Install the server:

    uv tool install "duckduckgo-mcp-server[browser]"

Register globally:

    ./scripts/install-mcp.sh
