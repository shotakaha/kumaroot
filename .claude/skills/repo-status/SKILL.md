---
name: repo-status
description: Summarize the state of a project that uses the shared Taskfile conventions (branch, uncommitted changes, unpushed commits, latest tag, next version, outdated dependencies) in one read-only report. Use when the user asks for the status, what's pending, or where the repo stands, or invokes /repo-status.
---

# Repo status

Read-only. Change nothing: no commits, no pushes, no tags, no file edits.

Run the shared tasks from the repo root (defined in `templates/Taskfile.yml` and `templates/tasks/`). If a task is missing, say so rather than running a raw equivalent that might differ.

## Steps

1. **`task status`** — branch and working-tree state.
2. **`task log`** — recent commits. Use `task log:last-tag` for commits since the last tag. If `log:last-tag` is not defined in the project, use `git log --oneline $(git describe --tags --abbrev=0)..HEAD` instead, or `task log` if there are no tags.
3. **`task bump:check`** — the next version and increment detected from Conventional Commits. Dry run. It exits non-zero with `NO_COMMITS_TO_BUMP` when no commit since the last tag is release-worthy. Report that as "no release-worthy commits since the last tag", not as a failure.
4. **`task deps:outdated`** — outdated direct dependencies.
5. Optional, only when asked for a security view: **`task deps:audit`**.

## Report

Give a short report in this order:

- Branch, and whether it is clean, dirty, or ahead of its upstream (unpushed commits).
- Last tag, commits since that tag, and the detected next version (patch/minor/major).
- Outdated dependencies: count and the most notable ones.
- Anything that needs a decision from the user (for example, uncommitted changes before a release).

Do not suggest a fix that changes files without asking. Hand off to the `release` or `deps-update` skill if the user wants to act.
