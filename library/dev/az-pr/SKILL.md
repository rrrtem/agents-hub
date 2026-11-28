---
name: az-pr
description: "Create a pull request from the current branch. Use when asked to create a PR, open a PR, submit changes, push and create PR, or '/pr'. Triggers: 'create PR', 'open PR', 'make PR', 'submit PR', 'push and PR', 'создай PR', 'создай пр', 'открой пр'."
---

# Create Pull Request — az-pr

Create a PR from the current branch with proper context gathering. Do not use AskUserQuestion — complete autonomously.

---

## Step 1: Gather Context

Run these in parallel:

```bash
# Uncommitted changes
git status
git diff

# Current branch
git branch --show-current

# Target branch (default: main)
# Check upstream
git rev-parse --abbrev-ref @{upstream} 2>/dev/null || echo "No upstream branch"

# Existing PR?
gh pr view --json url,title 2>/dev/null || echo "No PR exists"
```

If a PR already exists, inform the user and stop.

---

## Step 2: Commit Uncommitted Changes

If there are uncommitted changes:

1. Review the diff to understand what changed
2. Write a commit message following CLAUDE.md conventions (if any)
3. Stage and commit

If no uncommitted changes and no commits ahead of target branch, inform the user there's nothing to create a PR for.

---

## Step 3: Push to Origin

```bash
git push -u origin $(git branch --show-current)
```

---

## Step 4: Review Full PR Diff

Review ALL changes that will be in the PR (not just the last commit):

- Use `mcp__conductor__GetWorkspaceDiff` if available
- Fallback: `git diff main...HEAD`

This informs the PR title and description — describe the complete set of changes.

---

## Step 5: Create PR

```bash
gh pr create --base main --title "<title>" --body "<body>"
```

- **Title:** under 80 characters, summarizes the change
- **Description:** under 5 sentences, covers ALL changes in the branch diff (not just the last commit)

Return the PR URL when done.

---

## Step 6: Handle Failures

If any step fails, ask the user for help. Do not retry blindly.

---

## Environment Detection

- **Conductor:** use `mcp__conductor__GetWorkspaceDiff` for diff review in Step 4
- **Standalone:** use `git diff main...HEAD`
- Target branch defaults to `main` unless specified otherwise
