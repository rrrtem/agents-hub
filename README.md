# ~/.agents: the AI stack hub

One source of truth for skills, plugins, MCP servers and shared instructions, used by Claude Code and Codex.

| Path | What it is |
|---|---|
| `AGENTS.md` | Shared global instructions. Codex reads it as `~/.codex/AGENTS.md` (a link); Claude imports it from `~/.claude/CLAUDE.md` |
| `library/<topic>/<skill>/` | The only real copy of each skill. Topics: research, texts, thinking, design, 3d, video, publishing, dev, system |
| `skills/` | Generated links, read by Codex. Don't edit by hand |
| `~/.claude/skills/` | Generated links, read by Claude Code. Don't edit by hand |
| `stack.toml` | Manifest: every skill, plugin and MCP server, with its topic, source and version |
| `bin/stack-links` | Regenerates both link views from `library/` |
| `_archive/` | Retired skills as `.tgz`, removed MCP entries, the old `CLAUDE.md` |
| `.quarantine/` | Downloads under review (not tracked) |

Not tracked here, because their apps rewrite them: `skills/superset-*` and `commands/` (Superset).

## Common tasks (until the `stack` command exists)

- **Add your own skill:**
  1. Create `library/<topic>/<name>/SKILL.md`.
  2. Run `bin/stack-links`.
  3. Add an entry to `stack.toml`.
  4. Commit.
- **Move a skill to another topic:** `git mv library/<old>/<name> library/<new>/<name>`, then run `bin/stack-links`, update `stack.toml` and commit.
- **Retire a skill:**
  1. Run `tar -czf _archive/<topic>/<name>-<date>.tgz -C library/<topic> <name>`.
  2. Remove the folder.
  3. Run `bin/stack-links`, update `stack.toml` and commit.
- **Check for changes made behind your back:** `git status`. Anything listed that you didn't do yourself needs a look before you commit it.

Restore point from before the hub existed: `~/Backups/agent-stack-2026-11-28.tgz`.
