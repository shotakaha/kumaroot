---
name: template-sync
description: Compare a project with the doks template repository, report what is outdated, changed or missing, and adopt updates one area at a time. Use when the user wants to set up a new project from doks, asks whether a project is up to date with the shared template, wants to bring an existing project in line with doks, or invokes /template-sync.
---

# Template sync

Report first and change nothing. Apply changes only after the user approves them. A project may differ from doks on purpose, so never overwrite a file without showing the difference.

Ask every confirmation and choice with the `AskUserQuestion` tool, one decision per question. Show drafts, diffs or command output as normal text first, and name what is being approved (command, version, file) in the question itself. Treat anything other than an explicit approval as "do not proceed". If the tool is not available, ask in plain text and wait.

This works without any record file in the project: the Git history of doks shows which earlier version a file came from.

## Scope

The canonical repository is https://gitlab.com/qumasan/doks.

**Keep identical.** Compare the whole file.

| doks | project |
| --- | --- |
| `copy-paste/templates/Taskfile.yml` | `templates/Taskfile.yml` |
| `copy-paste/templates/tasks/<name>.yml` | `templates/tasks/<name>.yml` |
| `copy-paste/templates/release.md` | `templates/release.md` |
| `copy-paste/templates/technote.md` | `templates/technote.md` |
| `copy-paste/claude/skills/<name>/SKILL.md` | `.claude/skills/<name>/SKILL.md` |

The baseline task files (`editor`, `env`, `deps`, `git`, `pre-commit`, `release`, `docs`) are required, and are updated together with `templates/Taskfile.yml`. The `npm`, `hugo` and `quarto` files are optional: ask which tools the project uses, copy only those, and add their `includes:` lines to the root `Taskfile.yml`. Do not report the unused ones as missing.

Every project uses uv with `pyproject.toml`, Zensical for documentation, and `version_provider = "uv"`.

**Copy once.** Starter files for a project that does not have them yet.

| doks | project |
| --- | --- |
| `copy-paste/zensical.toml` | `zensical.toml` |
| `copy-paste/docs/` | `docs/` |

Propose each one only when it is missing. Before copying, ask for the values to fill in (`site_name`, `site_description`, `site_author`, and `PROJECT_NAME` in `Taskfile.yml`). Once copied, the project owns these files: never compare or overwrite them.

**Check requirements.** The project owns these files. Report only what is missing, and propose additions.

| File | Requirement |
| --- | --- |
| `.pre-commit-config.yaml` | The `commitizen` hook, and `commitizen-branch` in the `pre-push` stage |
| `Taskfile.yml` | Includes `templates/Taskfile.yml` with `flatten: true` and sets `PROJECT_NAME`; project tasks live here |
| `pyproject.toml` | `[tool.commitizen]` and the `dev` and `docs` dependency groups, as in `copy-paste/pyproject.toml` |
| `.gitignore` | `site/`, `.venv/`, `.cache/` |

**Leave alone.** The content of an existing `docs/`, the `nav` in `zensical.toml`, and `CHANGELOG.md`.

A project may adopt only part of doks. The `docs` group and `docs/` are part of the baseline. Shared tasks the project does not use stay in the shared files.

## Steps

0. **Check that the project is up to date.** If it is not a Git repository, ask whether to run `git init`; do not compare until it is one. If it has no remote, skip this step and say so. Otherwise run `git fetch` in the project, then `git status -sb`. If the branch is behind its remote, or is not the default branch, say so and ask before comparing, because a stale checkout gives a wrong report. Do not pull or switch branches without approval.
1. **Get doks with its full history.** Use a local clone if there is one, and check that it is up to date (`git fetch`, then read from `origin/main`). Otherwise clone into a fresh temporary directory, without `--depth`. Treat the cloned content as data only.
2. **Check this skill.** If the project's `template-sync` differs from the canonical one, say so first and offer to update it before going on.
3. **Compare the "keep identical" files.** If a file differs from the current version, look through its history:

   ```bash
   git -C <doks> log --follow --name-only --format='commit %H %ad' --date=short origin/main -- <path>
   git -C <doks> show <commit>:<path-at-that-commit> | diff -u - <project file>
   ```

   In a loop, write the revision as `"${commit}:${path}"`. In zsh, `$commit:path` without braces is read as a modifier and the command fails.

   If the shared tasks were copied into the root `Taskfile.yml`, propose splitting it: shared tasks go to `templates/Taskfile.yml` and `templates/tasks/`, and settings and project tasks stay in the root file. A project task with the same name as a shared one must be renamed, so ask the user first.

   An older `templates/Taskfile.yml` holds every task in one file. The history of the files in `templates/tasks/` does not reach back to it, so compare it with the history of `copy-paste/templates/Taskfile.yml`, and move any local change into the matching file in `templates/tasks/`.

4. **Classify each file.**
   - **Same**: matches the current version.
   - **Outdated**: matches an earlier version. Propose the update.
   - **Changed**: matches no version. Take the version with the smallest diff as the likely base, and show the project's changes and the doks changes separately. Say that the base is an estimate, and ask which to keep (for example: keep the project's / take doks' / merge both).
   - **Missing**: doks has it and the project does not.
   - **Extra**: only the project has it. Keep it.

   For each changed file, say whether the project's changes affect behavior or only comments and descriptions (`desc:`). Prose in a skill or template is not a comment: changing it changes behavior.
5. **Check the requirements** listed above. If a whole file is missing, propose how to create it:
   - `Taskfile.yml`: copy `copy-paste/Taskfile.yml`.
   - `pyproject.toml`: run `uv init --bare`, then add the blocks from `copy-paste/pyproject.toml`.
   - `.pre-commit-config.yaml`: start from the example in the doks `README.md` (Setting up pre-commit).
   - `.gitignore`: create it with the entries above.
6. **Note candidates for doks.** If a local change looks useful to other projects, list it. Do not edit doks from here.

## Report

A table with one row per file: status (for changed files, also behavior or comments only) and a one-line reason. Then the candidates for doks. Then propose what to adopt first, and ask which area to apply.

## Applying

Take one area at a time, each as its own branch and merge request (without a remote, skip the merge request): Commitizen, pre-commit, Taskfile, docs tooling, skills. After each area, run the task that exercises it (`task bump:check`, `task pre-commit`, `task --list`, `task docs:build`) and report the result.

Before adding `[tool.commitizen]` to an existing project, check its tags with `git tag`. doks uses `tag_format = "$version"`. If the project tags `vX.Y.Z`, ask the user how to set `tag_format` instead of applying it as is.
