# ~/.agents: the AI stack hub

One source of truth for skills, plugins, MCP servers and shared instructions, used by Claude Code and Codex.

## How it works

- **Masters:** every skill has one master copy in `library/<topic>/<skill>/`. Claude Code and Codex on this Mac read it through generated links, so a change is live in both tools at once.
- **Editing:** edit the master, then `stack save NAME -m "what changed"`. Never edit a copy.
- **Copies:** project repos get copies only for cloud agents (`stack export`). Each copy holds a `.stack-export.json` marker. Edits made in a copy come back only through `stack import` and your approval. Skills uploaded to claude.ai are copies too: re-upload after a change. The rules for agents are in `AGENTS.md`, under "Skills: one master, copies only for the cloud".
- **Anything from outside** (GitHub, other folders) goes to `.quarantine/` and is scanned. Only `stack approve`, run by you in your terminal, installs it.
- **Safety net:**
  - every change is a git commit in this folder, pushed to the private GitHub backup `rrrtem/agents-hub` (push only; see "Backup and cloud sessions");
  - `stack check` reports uncommitted changes, drift, secrets in plain text and missing guard rules;
  - MCP secrets live in the macOS Keychain, not in config files.
- **Inventory:** `stack.toml` lists what is installed and why. `registry.html` shows the same live. The history and the reasons behind the setup are in `~/Documents/skills-mcp-audit-2026-11-27.md`.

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
| `bin/with-secrets` | Starts an MCP server with its secrets read from the macOS Keychain; MCP configs point here instead of holding the values |
| `rules/codex.rules` | Codex guard rules; each line must also be in `~/.codex/rules/default.rules` |
| `rules/secrets.allow` | Generated: which exact server command gets which secret. `bin/with-secrets` refuses anything else |
| `tests/with-secrets-test.sh` | Attack tests for the wrapper, with dummy Keychain items. Run it yourself: `sh ~/.agents/tests/with-secrets-test.sh` |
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
| Finish an edit to a skill in the library | `stack save NAME -m "what changed"`: scans, commits that skill only, exports its project copies. A skill the scan finds something in is saved only in your own terminal |
| Bring in a new version of your own skill from a folder | `stack update NAME --from FOLDER` (or `stack add FOLDER --topic T --own` for a new one); then `stack approve` |
| Copy skills into a project repo for cloud agents | `stack export ig` (targets are listed under `[exports]` in `stack.toml`), then commit and push the repo |
| Take back edits someone made to those copies | `stack import ig`, then `stack approve` |
| See what's waiting | `stack staged` |
| Install a staged item | `stack approve <ID>`, only in your own terminal. Your own skill from your own folder with a clean scan installs at once. Internet skills, edits from project copies, and anything with scan findings show a short report and ask y/n |
| Drop a staged item | `stack discard <ID>` |
| Move a skill to another topic | `stack mv <name> <topic>` |
| Retire a skill | `stack archive <name>` |
| Bring it back | `stack restore <name>` |
| Sync MCP servers to the tools | `stack mcp` (dry run), then `stack mcp --apply` |
| See which secrets MCP servers need | `stack secret` |
| Save or replace a secret (for example a new API key) | `stack secret set GEMINI_API_KEY`: only in your own terminal; input is hidden. Press Enter without pasting to copy the value the configs hold now |
| Tamper and drift check, rebuild the page | `stack check` (also: secrets in plain text, secrets missing from the Keychain, guard rules removed) |
| Scan any folder | `stack scan <folder>` |

`add` and `update` never install anything: they download into `.quarantine/`, scan and show a diff. Only `approve` installs, and it refuses to run without a real terminal, so an agent can't approve its own download. `secret set` has the same gate.

Guards (listed under `[guards]` in `stack.toml`): Claude asks before editing the hub, skills, plugins, hook scripts or any agent config; Claude and Codex both refuse `stack approve`, `stack secret set` and Keychain reads; `curl` is not pre-allowed in Claude. A shell command can still write files, so `stack check` also compares the hub with git. Every change is a git commit, so `git -C ~/.agents log` is the history and `git revert` undoes a change.

## Backup and cloud sessions

- **Backup:** the hub is backed up to the private GitHub repo `rrrtem/agents-hub`.
  - `stack` pushes after every commit it makes. After a manual `git commit`, run `stack push`.
  - `stack check` says when commits are not backed up yet.
- **Push only:** the remote's fetch URL is a dead placeholder (`no-pull://push-only`), so `git pull` fails on purpose. Changes from outside come in only through quarantine and `stack approve`.
- **On a new Mac:**
  ```bash
  git clone https://github.com/rrrtem/agents-hub.git ~/.agents
  git -C ~/.agents remote set-url origin no-pull://push-only
  git -C ~/.agents remote set-url --push origin https://github.com/rrrtem/agents-hub.git
  ~/.agents/bin/stack links
  ```
- **Cloud sessions** (Claude Code on the web, Codex cloud):
  1. Create a fine-grained GitHub token with read-only Contents access to this repo only. This link pre-fills the form; set "Only select repositories" to `agents-hub` by hand, since GitHub pre-selects "All repositories": https://github.com/settings/personal-access-tokens/new?name=agents-hub-cloud-read&description=Read-only%20access%20to%20agents-hub%20for%20cloud%20sessions&target_name=rrrtem&expires_in=365&contents=read
     Keep the token in the cloud environment's secret settings, or save it to the Keychain with `stack secret set AGENTS_HUB_TOKEN`, never in a file or a chat.
  2. Add it as the secret `AGENTS_HUB_TOKEN` in the environment's settings.
  3. Put this in the environment's setup script, listing the skills you want (`topic:texts` or `all` also work):
  ```bash
  git -c http.extraHeader="Authorization: Basic $(printf 'x-access-token:%s' "$AGENTS_HUB_TOKEN" | base64 | tr -d '\n')" \
    clone -q --depth 1 https://github.com/rrrtem/agents-hub.git "$HOME/.agents-hub"
  sh "$HOME/.agents-hub/bin/cloud-install" writing-substance rrrtem-voice
  ```
  The skills there are read-only copies. Change them on the Mac with `stack save`, then push. The next cloud session picks up the change.

Restore point from before the hub existed: `~/Backups/agent-stack-2026-11-28.tgz`.
