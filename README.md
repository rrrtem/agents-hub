# ~/.agents: the AI stack hub

One source of truth for skills, plugins, MCP servers and shared instructions, used by Claude Code and Codex.

| Path | What it is |
|---|---|
| `AGENTS.md` | Shared global instructions. Codex reads it as `~/.codex/AGENTS.md` (a link); Claude imports it from `~/.claude/CLAUDE.md` |
| `library/<topic>/<skill>/` | The only real copy of each skill. Topics: research, texts, docs, thinking, design, 3d, video, publishing, dev, system |
| `skills/` | Generated links, read by Codex. Don't edit by hand |
| `~/.claude/skills/` | Generated links, read by Claude Code. Don't edit by hand |
| `stack.toml` | Manifest: every skill, plugin and MCP server, with its topic, source, version and target tools |
| `registry.html` | Generated page of everything installed, with warnings (not tracked) |
| `bin/stack` | The one command (see below) |
| `bin/stack-links`, `bin/stack-registry`, `bin/skillscan.py` | Link views, registry page, scanner (`stack` calls them) |
| `_archive/` | Retired skills as `.tgz` (plus their manifest entry), removed MCP entries, the old `CLAUDE.md` |
| `.quarantine/` | Staged downloads waiting for approval, and config backups (not tracked) |

Not tracked here, because their apps rewrite them: `skills/superset-*` and `commands/` (Superset).

## The `stack` command

`~/.local/bin/stack` links to `bin/stack`.

| Task | Command |
|---|---|
| See everything by topic | `stack ls`, or open `registry.html` |
| Add a skill from GitHub or a folder | `stack add owner/repo --topic research [--path skills/x] [--name x]` |
| Check for upstream updates | `stack update` (all pinned GitHub skills) or `stack update here-now` |
| See what's waiting | `stack staged` |
| Install a staged item | `stack approve <ID>`: only in your own terminal; you type the skill name to confirm |
| Drop a staged item | `stack discard <ID>` |
| Move a skill to another topic | `stack mv <name> <topic>` |
| Retire a skill | `stack archive <name>` |
| Bring it back | `stack restore <name>` |
| Sync MCP servers to the tools | `stack mcp` (dry run), then `stack mcp --apply` |
| Tamper and drift check, rebuild the page | `stack check` |
| Scan any folder | `stack scan <folder>` |

`add` and `update` never install anything: they download into `.quarantine/`, scan and show a diff. Only `approve` installs, and it refuses to run without a real terminal, so an agent can't approve its own download. Every change is a git commit, so `git -C ~/.agents log` is the history and `git revert` undoes a change.

Restore point from before the hub existed: `~/Backups/agent-stack-2026-11-28.tgz`.
