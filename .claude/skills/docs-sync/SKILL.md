---
name: docs-sync
description: Check that the project documentation matches the real project, by building the docs and comparing documented commands and task names with the actual Taskfile. Use when the user asks to check, sync or verify the docs, or invokes /docs-sync.
---

# Docs sync

Read-only by default. Report mismatches first; edit only after the user agrees.

Ask every confirmation and choice with the `AskUserQuestion` tool, one decision per question. Show drafts, diffs or command output as normal text first, and name what is being approved (command, version, file) in the question itself. Treat anything other than an explicit approval as "do not proceed". If the tool is not available, ask in plain text and wait.

## Steps

1. **`task docs:build`** — build the documentation. Report every warning and error.
2. **Task names.** List the tasks with `task --list`. Find task names mentioned in README.md, AGENTS.md, CLAUDE.md, CONTRIBUTING.md and docs/ (for example `task xyz`). List any name that does not exist in the Taskfile.
3. **Shared conventions.** Check that the docs describe the shared tasks in the same words as `templates/Taskfile.yml` and `templates/tasks/` (for example `bump:*`, `docs:release`, `push:release`). Flag stale descriptions.
4. **CHANGELOG.** Check that the latest entry matches the latest tag (`git describe --tags --abbrev=0`). Flag a gap.

## Report

- Build result: pass or fail, with the warnings.
- A table of mismatches: file, line, what the doc says, what is actually true.
- Proposed edits, grouped by file. Ask before applying them, one question per file (options: apply / skip).

Use the `document-writer` agent for the wording of larger rewrites, if the user asks for it.
