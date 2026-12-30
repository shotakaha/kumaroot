---
name: deps-update
description: Update project dependencies using the shared Taskfile conventions (review outdated, audit, upgrade, run checks, commit the lock file separately). Use when the user asks to update dependencies, upgrade packages, fix a vulnerability in dependencies, or invokes /deps-update.
---

# Dependency update

Updates change the lock file, so confirm with the user before running any `task deps:update`. Never commit or push without asking.

Ask every confirmation and choice with the `AskUserQuestion` tool, one decision per question. Show drafts, diffs or command output as normal text first, and name what is being approved (command, version, file) in the question itself. Treat anything other than an explicit approval as "do not proceed". If the tool is not available, ask in plain text and wait.

## Steps

1. **`task deps:outdated`** — show what would change. Present it to the user.
2. **`task deps:audit`** — check for known vulnerabilities. Report any findings first; they decide the scope of the update.
3. Ask the user whether to update everything (`task deps:update`) or only specific packages (options: everything / specific packages / cancel). Do not pick the scope on their behalf.
4. Run the chosen update. Then run the project's checks: `task format:check` or `task check` if present, and `task test` if present. Use the task names the project defines; skip any that don't exist and say so.
5. Review `git diff --stat`. Lock-file changes should be the only changes. Report anything else.
6. Propose a commit message such as `chore(deps): update dependencies`, and ask the user before committing (options: commit / do not commit). If the project separates the lock file, use a separate commit.

## Notes

- If a check fails after the update, stop and report the failure with its output. Do not pin or revert packages without asking.
- Follow the project's own CLAUDE.md/AGENTS.md if it has dependency rules (for example, pinned versions).
