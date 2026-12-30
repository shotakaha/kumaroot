# AGENTS.md

This is the canonical developer guidance file for this repository.
It is referenced by `CLAUDE.md` (Claude Code) and used directly by other AI agents (e.g. Codex).

## Project Overview

**KumaROOT** is a documentation project for high-energy physics tools (mainly ROOT). The documentation uses Sphinx with MyST Parser (supporting both Markdown and reStructuredText).

**Key characteristics:**

- Target audience: Physics students/researchers with basic ROOT knowledge
- Purpose: "逆引き形式" (inverted reference/purpose-based organization) - "〇〇したい" (I want to do X)
- Language: Japanese (with some English technical content)
- Built with Sphinx + MyST Parser, published on Read the Docs

## Development Commands

### Setup

```bash
uv sync --all-groups
source .venv/bin/activate
```

### Documentation Preview

```bash
task docs:serve      # Preview docs locally with live reload
task docs:build      # Build docs as static HTML
task docs:pdf        # Build docs as PDF
```

### Dependency Management

```bash
task deps:setup      # Setup Python environment (uv sync --all-groups)
task deps:outdated   # List outdated packages
task deps:audit      # Audit dependencies for vulnerabilities
task deps:update     # Update all dependencies
```

### Pre-commit Hooks

```bash
task pre-commit:setup       # Install pre-commit hooks (pre-commit, commit-msg, pre-push)
task pre-commit             # Run pre-commit hooks on all files
task pre-commit:update      # Update pre-commit hooks to latest versions
task pre-commit:uninstall   # Uninstall pre-commit hooks
```

### Version Management (Commitizen)

```bash
task version              # Show current version
task bump:check          # Preview next version bump (dry-run)
task bump:patch          # Bump PATCH version with commitizen
task bump:minor          # Bump MINOR version with commitizen
task bump:major          # Bump MAJOR version with commitizen
task bump:month          # Alias for bump:minor (new calendar month)
task bump:year           # Alias for bump:major (new calendar year)
```

**Custom Versioning Scheme:**

This project uses a **calendar-based semantic versioning** scheme (YYYY.MM.PATCH). See [Version Management Strategy](#version-management-strategy) for when to bump each part.

**Important notes:**

- `task bump:patch` always bumps the PATCH version（configured in Taskfile.yml）
- `task bump:check` previews the next version without making changes
- Automatic increment detection is disabled; all bumping is explicit
- All bump tasks include `--check-consistency --changelog` flags
- Current version: see `version` in `pyproject.toml` (or run `task version`)
- Example version progression: `2026.3.x` → `2026.4.0`（new month）→ `2027.1.0`（new year）

### Pushing Commits and Tags

```bash
task push          # git push origin HEAD
task push:tags      # git push origin HEAD --tags
task push:main      # Same as push, but aborts unless the current branch is main
```

Pushing a `v*` tag triggers `.github/workflows/release.yml`, which creates a GitHub Release
whose body links to `CHANGELOG.md`. For the full bump-and-release sequence see
[Cutting a Release](#cutting-a-release).

### Editor, Status, and Examples

```bash
task code           # Open VS Code at the project root
task zed            # Open Zed at the project root
task status         # Show Git status
task log            # Show commit history (all branches)
task examples:export  # Export marimo apps in marimo/ to HTML (docs/source/_static/marimo/)
```

`task examples:export` is the export step described in [Sample Code Management](#sample-code-management).

The shared tasks from `templates/Taskfile.yml` also define `docs:release` and `push:release`
(GitLab release notes). This project is on GitHub and does not use them.

## Documentation Structure

### Directory Organization

```text
docs/source/
├── altair/           # Altair visualization library
├── arduino/          # Arduino hardware platform
├── command/          # Command-line tools (git, npm, etc.)
├── docker/           # Docker containerization examples
├── dvr/              # DVR/video recording topics
├── emacs/            # Emacs editor
├── gadget/           # Hardware gadgets and tools
├── gas/              # Google Apps Script
├── geant4/           # GEANT4 simulation framework
├── git/              # Git version control
├── html/             # HTML/CSS topics
├── hugo/             # Hugo static site generator
├── hvplot/           # hvPlot interactive visualization
├── latex/            # LaTeX document preparation
├── matplotlib/       # Matplotlib plotting library
├── mkdocs/           # MkDocs documentation tool
├── myst/             # MyST Markdown parser
├── numpy/            # NumPy array library
├── pandas/           # Pandas data manipulation
├── plotly/           # Plotly interactive plots
├── polars/           # Polars data processing
├── preface/          # Project preface and introduction
├── python/           # General Python library guides
├── quarto/           # Quarto publishing system
├── raspi/            # Raspberry Pi platform
├── redpitaya/        # Red Pitaya FPGA platform
├── root/             # ROOT data analysis framework
├── rust/             # Rust programming language
├── sphinx/           # Sphinx documentation tool
├── streaming/        # Data streaming topics
├── streamlit/        # Streamlit web framework
├── typst/            # Typst document preparation
├── vscode/           # Visual Studio Code editor
├── windows/          # Windows OS topics
├── zed/              # Zed editor
├── zensical/         # Zensical project
└── conf.py           # Sphinx configuration
```

Other directories at the repository root:

- `changelogs/` — yearly changelog archives (`2022.md` to `2024.md`)
- `g4examples/` — Geant4 example copies and their `Taskfile.yml` (see [`g4examples/README.md`](./g4examples/README.md))
- `marimo/` — marimo apps (`python-*.py`, `root-*.py`); see [Python Examples](#python-examples-marimo)
- `notebooks/` — **legacy**: output of the pre-2026 jupytext setup, not regenerated. Do not edit; use `marimo/` instead
- `scripts/` — **legacy**: a stale copy (last updated 2024-12), not managed by any tool. Do not edit; use `marimo/` instead

### File Naming Convention

- **Usage/getting started**: `<category>/<category>-usage.md`
- **Features/examples**: `<category>/<category>-<feature>.md`
- **Docker examples**: `docker/docker-example-<osname>.md`

Examples:

- `docker/docker-usage.md` - Main Docker index with toctree
- `docker/docker-example-ubuntu.md` - Ubuntu Docker guide
- `docker/docker-example-almalinux.md` - AlmaLinux Docker guide
- `matplotlib/matplotlib-usage.md` - Matplotlib main index
- `matplotlib/matplotlib-rcparams.md` - Matplotlib rcParams documentation

## Documentation Style Guidelines

### Japanese Text Formatting

- Follow **JTF (Japan Typesetting Foundation) style guide** for spacing and punctuation
- Use full-width Japanese punctuation: `。` (period) and `、` (comma)
- Remove spaces between Japanese and English: `DockerコンテナーでRaspberry Pi環境` not `Docker コンテナーで Raspberry Pi 環境`
- Use katakana for foreign words: `オススメ` not `お勧め`
- Use hiragana for common verbs: `もっとも` not `最も`

### Git Command Pages (`docs/source/git/`)

- Title: `<目的>したい（`git xxx`）` with single backticks around the command, e.g. `ブランチを切り替えたい（`git switch`）`
- Use single backticks for inline command names and option headings, e.g. `（`-h`）`, `（`--global`）`
- Code blocks use `console` with `$` prompts
- Write Git versions as `Git 2.23` with a space, and match the release number as published (e.g. `Git 2.27.0`)
- Commands that were split out of `git checkout` (`switch`, `restore`) are introduced in a `:::{note}` block with the 2.23 release
- Personal alias and config values are examples; use placeholders for names and emails (e.g. `"Your Name"`, `"you@example.com"`)
- Refer to sibling pages with plain Markdown links (`[](./git-switch.md)`); avoid anchors on Japanese headings, which do not resolve reliably

### Content Organization - "逆引き形式"

Each guide follows purpose-driven organization. The structure varies by content type:

#### Docker/Infrastructure Examples

1. **Title**: `<Purpose>したい（`identifier`）` (e.g., "Ubuntuしたい（`ubuntu`）")
2. **Overview**: Brief explanation of what this tool/service is
3. **Basic Setup**: docker-compose.yaml or installation example first
4. **Use Cases**: 3-5 practical scenarios with code examples
   - パッケージをインストールしたい (I want to install packages)
   - 開発環境として使いたい (I want to use as dev environment)
   - テスト環境として使いたい (I want to use as test environment)
5. **Version/Characteristics Info**: Comparison tables
   - バージョンについて (Version information)
   - 特徴 (Characteristics) - Merits, Demerits, Best use cases
6. **References**: Links to official documentation

#### Technical Reference (ROOT, gStyle, etc.)

This section documents the basic style for ROOT method and feature documentation. The style prioritizes clarity and conciseness over elaborate structure.

**Basic Structure** (based on `root-th1-fill.md` pattern):

1. **Title**: `<Purpose>したい（`method/identifier`）` (e.g., "データを入力したい（`TH1::Fill`）")
2. **C++ Code Example**: Practical code with `#include` headers
3. **Brief Explanation**: Concise description of what the method does
4. **Python Code Example**: Equivalent Python code if applicable
5. **Conceptual Section**: Understanding the method
   - **Method Signature**: Include parameter types and return values
   - **Parameters/Return Values**: Clear, concise explanation
   - Show relationships between parameters (e.g., weight vs. error in histograms)
6. **Implementation Sections**: How to use the method for specific purposes
   - Subsections organized by use case: "単一の値を入力したい" (single value), "データの重みを追加したい" (weighted data), etc.
   - Include practical code examples for each use case
7. **Related Methods**: Cross-references to related documentation
8. **References**: Links to official documentation

**Key Principles:**

- Keep explanations brief and focused on practical use
- Organize subsections by real-world use cases ("〇〇したい" format)
- Avoid overly elaborate structures; focus on essential information
- Include both C++ and Python examples when applicable
- Method signatures and parameters should be clearly documented but concisely formatted

**Example Subsection Pattern:**

When documenting multiple use cases of a single method, organize subsections by purpose-driven use cases. Each subsection should follow this pattern:

```markdown
## セクションタイトル（`Method`）

[Brief explanation]

[Code example]

[Short explanation]
```

Subsection titles should be purpose-driven using "〇〇したい" format (e.g., "1次元ヒストグラムを描画したい", "フィルター条件付きで描画したい"). This approach keeps documentation focused and prevents verbosity while maintaining clarity and completeness.

#### CLI Tool Chains (tsc, rollup, clasp, etc.)

This pattern applies to command-line tools that form a build/deploy chain (e.g. `docs/source/gas/gas-typescript.md`, `docs/source/gas/gas-rollup.md`), where readers need to go from "install" to "run the command that matters" quickly, then read reference/config details afterward.

This pattern does not apply to the general-purpose command pages in `docs/source/command/` (`find`, `grep`, `uv`, `npm`, etc.). Those are single tools rather than chains, so they use their own layout: a minimal `console` example under the title, a short description with `seealso` links to related commands, usage sections (`## 〇〇したい（`-x`）`), and an optional `## リファレンス` list of external links.

**Basic Structure**:

1. **Title**: `<Purpose>したい（`command`）` (e.g., "トランスパイルしたい（`tsc`）", "バンドルしたい（`rollup`）")
2. **Quick example**: A minimal `console` block showing the bare command (no output needed) right under the title, before any explanation
3. **インストールしたい（`package-name`）**: `npm install --save-dev ...` and what the package(s) do
4. **The command readers actually run day-to-day**: e.g. "型チェックだけしたい（`tsc --noEmit`）" — put this right after install, ahead of deeper reference material
5. **Supporting concepts**: e.g. "型をつけたい" (language feature primer), only as deep as needed to use the tool
6. **スクリプト設定したい（`package.json`）**: `npm scripts` wiring, showing how this tool composes with the others in the chain (`build`/`bundle`/`push`/`deploy`)
7. **設定したい（`config-file`）**: the detailed config file (`tsconfig.json`, `rollup.config.js`), documented option-by-option, last

**Key Principles:**

- Order sections by how a reader would actually use the tool, not by document completeness — install and the command they'll run most often come before the detailed config file walkthrough
- Keep multi-tool workflows (TypeScript → rollup → clasp) consistent across pages: same npm script names (`build` = typecheck, `bundle` = rollup, `push`/`pull`/`deploy` = clasp), same directory layout (e.g. a single output directory holding both the bundle and `.clasp.json`)
- Cross-link sibling pages in the chain with plain Markdown links (`[`rollup`](./gas-rollup.md)`) rather than in-page anchors — anchors on Japanese headings don't resolve reliably with this Sphinx/MyST setup
- Verify config file examples actually run (watch for missing commas, wrong plugin import names, etc.) rather than trusting hand-written samples
- Base config examples on a real working project when one is available, not just official docs, since defaults and plugin option quirks (e.g. `@rollup/plugin-typescript`'s `outDir`/`declaration` options) are easy to get subtly wrong from memory

#### Geant4 (Geant4の使い方)

Pages under `docs/source/geant4/` (e.g. `geant4-usage.md`, `geant4-run-manager.md`, `geant4-step-steppoint-position.md`) document Geant4 C++ classes and methods. Readers arrive with a goal ("ランマネージャーを取得したい"), so pages are organized by use case, with code first.

- **Directory**: flat, `docs/source/geant4/`. Names are `geant4-<topic>[-<subtopic>].md` in lowercase with hyphens only (no underscores, no capitals)
- **Hierarchy**: `geant4-usage.md` (one H2 per goal, each holding a `{toctree}`) → category hub (e.g. `geant4-source.md`, `geant4-step.md`) → leaf page. One leaf per class, method, or concrete object (e.g. `geant4-source-particlegun-energy.md`)
- **Hub pages**: H1 `<Topic>したい`, a short intro, then a `{toctree}` with `maxdepth: 1`. Every new hub must be registered in an H2 of `geant4-usage.md`; otherwise Sphinx reports it as an orphan
- **Leaf page structure**:
  1. **Title**: `<目的>したい（`identifier`）` with full-width parentheses and one pair of backticks around the identifier (e.g. `入射エネルギーしたい（`SetParticleEnergy`）`). Use the class or method name as the identifier; for a particle name or a file, use that name (e.g. `geantinoしたい（`geantino`）`). The verb may be `しりたい`、`作りたい`、`切り替えたい` when it fits the goal
  2. **Code first**: the first block directly under the title, before any explanation. Use `cpp` for C++ classes, `console` for shell steps, and `cfg` for macro commands
  3. **Explanation**: 1–3 sentences
  4. **Admonitions** as needed: `:::{note}`, `:::{hint}`, `:::{caution}`
  5. **Use-case sections**: H2 per use case, `〇〇したい（`Method`）`, each with a code block and short explanation
  6. **Closing**: a `:::{seealso}` list of Doxygen links, or an H2 `## リファレンス`. Add it only when the page documents a Geant4 class or method. Do not link a URL you have not opened: for example, `G4PhysicalConstants_8hh.html` returns 404 for 11.2.0
- **Example pages** (`geant4-examples-b1.md` etc.): H1 with a figure → intro → `## ビルドしたい（cmake）` (`console`) → `## メイン（exampleB1.cc）` → one H2 per user class → `## ディレクトリ構造` → `## リファレンス`
- **Error pages** (`geant4-errors.md`): H2 names the symptom, then `### エラーの内容` (use `{dropdown}` for long logs), then `### 対処方法`
- **Markup rules**:
  - No front matter, tags, or `literalinclude`; all code is inline fenced blocks
  - Code fence languages: `cpp`, `console` (use `//` for comments, since `#` at line start reads as a prompt), `cfg` (Geant4 macros), `cmake`, `text`
  - Cross-reference sibling pages with plain links without extension or anchor: `[G4Step](geant4-step)`
  - Admonitions use the `:::{name}` colon-fence form with blank lines around the content
- **Reference links**: point to the Geant4 Doxygen reference for the version the docs target (currently 11.4.0, `https://geant4.kek.jp/Reference/11.4.0/...`). The KEK mirror does not yet host 11.4.3, so keep 11.4.0 until it does. When the version changes, update these links in one pass
- **Code sample verification**: check code samples against Geant4 **11.4.3**. The local source is at `/Users/shotakaha/geant4/v11.4.3/source` (outside this repo). Look up class and method signatures and default values there, not only in the Doxygen reference
- **Exceptions by page type**: the leaf structure above does not apply to these pages, and they are not inconsistencies:
  - **Hub pages** (`geant4-usage`, `geant4-event`, `geant4-track`, `geant4-material`, etc.): a short intro and a `{toctree}`. No code block is required
  - **Concept pages** (`geant4-overview`, `geant4-cpp`, `geant4-singleton`, `geant4-versions`, etc.): the H1 names the topic, and prose may come first
  - **Install and environment pages** (`geant4-install-*`, `geant4-build`, `geant4-shell`, `geant4-switch`, etc.): `console` steps come first. Doxygen links are not required
  - **Macro pages** (`geant4-macro*`): a `cfg` block comes first
  - **Recipe pages** that combine several classes (`geant4-calorimeter`, `geant4-hodoscope`, `geant4-sensor-photon`, `geant4-qe`): the H1 names the goal, and the closing `seealso` lists the classes used
  - **Example pages** and **error pages**: follow their own structures above
- **Scope of the title and code rules**: pages whose identifier is a user-defined function (e.g. `BuildWorld`) do not have a Geant4 class to link. Document them with the Geant4 classes they call
- **Geometry pages** (`geant4-geometry-*`): name functions by the volume they return
  - `Build*` returns a `G4LogicalVolume*` (e.g. `BuildWorld`, `BuildWaterTank`)
  - `Setup*` returns a `G4VPhysicalVolume*` and places a logical volume (e.g. `SetupWorld`)
  - Arguments are `const G4String&` or `G4double` with default values, in the order name → material → size. Use camelCase, following the Geant4 examples (`worldSizeXY`, `envSizeZ`)
  - Spell out unused arguments explicitly as `nullptr`, `false`, or `0` with a `//` comment. Do not omit them

### Code Examples

- Lead with practical code (YAML, config) before explanations
- Include console output with `$ prompt` format
- Use Japanese comments with English code
- Show expected output/results

## Pre-commit Hooks Configuration

The repository uses pre-commit hooks for code quality:

```yaml
# .pre-commit-config.yaml
- Commitizen: Validates commit messages (conventional commits)
- Standard hooks: Trailing whitespace, merge conflicts, case conflicts
- JSON/TOML/YAML/XML validation
- Ruff: Python code formatting
```

**Important notes:**

- All commits must follow conventional commit format (enforced by commitizen)
- Pre-commit hook may auto-format markdown/Python code
- If formatting changes occur after commit, the commit will be retried with amended changes

## Sphinx Configuration

**Key extensions:**

- `myst_parser`: Markdown support with extended syntax
- `sphinx_tags`: Tag-based navigation
- `sphinx_rtd_theme`: Read the Docs theme
- `sphinx_design`: Card/grid layouts
- `sphinx_copybutton`: Copy code button
- `sphinxcontrib.mermaid`: Diagram support

**MyST Parser enabled extensions:**

- Math: amsmath, dollarmath
- Content: colon_fence, deflist, fieldlist, html_admonition, html_image
- Text: replacements, smartquotes, strikethrough, substitution, tasklist

**Markdown features:**

- Code fences with syntax highlighting
- Math: `$inline$` and `$$display$$`
- Definition lists, task lists
- Admonitions: `:::{note}`, `:::{warning}`, etc.
- Strikethrough: `~~text~~`

**Page description (`<meta name="description">`):**

- Do not set a site-wide description in `conf.py`; `myst_html_meta` there only holds shared keys (e.g. `keywords`)
- To set a description for one page, add it to that page's frontmatter:

  ```markdown
  ---
  myst:
    html_meta:
      "description lang=ja": "ページの概要"
  ---
  ```

- Pages without this key get a description auto-generated from the body by `sphinxext-opengraph` (`ogp_enable_meta_description = True`)
- Do not use a top-level `html_meta` key in frontmatter; it is deprecated (since myst-parser v0.18.1) in favor of the `myst:` key

## Best Practices for Technical Reference Documentation

### C++ Header Files

- **Always include headers explicitly** in all C++ code examples
- Common headers for ROOT documentation:
  - `#include <TStyle.h>` - gStyle-related methods
  - `#include <TROOT.h>` - gROOT color management
  - `#include "ROOT/RDataFrame.hxx"` - RDataFrame API

Example:

```cpp
#include <TStyle.h>

gStyle->SetHistLineWidth(2);
```

### Parameter/Bit Documentation

When documenting methods with complex parameter structures:

1. **Show default values clearly**: Use a dedicated subsection "デフォルト値（value）の説明"
2. **Create detailed reference tables**:
   - For bit structures: Position | Bit Value | Description
   - For parameters: Parameter Name | Type/Range | Description
3. **Include calculations**: Show how final values are computed from parameters
4. **Multiple configuration examples**: Provide 3-4 different real-world configurations

Example structure:

- Minimal configuration
- Standard/recommended configuration
- Detailed/full configuration
- Simplified alternative configuration

### Cross-References

- Link related methods in "Related Methods" or similar section
- Example: SetOptFit documentation references SetOptStat
- Use: `[SetOptStat](./root-gstyle-setoptstat.md)`

### Code Examples Organization

For technical reference docs:

```text
1. Quick reference at top (C++ with headers + Python)
2. Conceptual section explaining parameters
3. Multiple configuration examples with subsections
4. Practical use cases (papers, presentations, analysis)
5. Cross-references to related methods
6. Official documentation links
```

## Common Workflows

### Adding a New Docker Example

1. Create `docker/docker-example-<osname>.md`
2. Follow the structure: Title → Overview → Setup (YAML) → Use cases → Version table → Characteristics
3. Add entry to `docker/docker-examples.md` toctree
4. Include characteristics section with: メリット (Merits), デメリット (Demerits), 最適な用途 (Best use cases)
5. Run `task pre-commit` to validate
6. Commit per [Commit types used in this project](#git-workflow) (new page → `feat`)

### Adding a New Guide - General Purpose

1. Create `<category>/<category>-<feature>.md`
2. Register in toctree of main index file
3. Follow purpose-based ("したい") organization
4. Include code examples before explanations
5. Ensure JTF style compliance
6. Commit per [Commit types used in this project](#git-workflow) (new page → `feat`)

### Adding a New ROOT/Technical Reference Guide

1. Create `root/<root>-<method>.md` following the pattern
2. Start with quick reference (C++ with headers + Python)
3. Add conceptual section explaining how the method works
4. Provide 3-4 different configuration examples with clear subsections
5. Include practical use cases（論文用、プレゼンテーション用、データ分析用）
6. Add cross-references to related methods when applicable
7. Include official ROOT documentation links
8. Ensure all code examples have proper language markers (`cpp`, `python`, `text`)
9. Use full-width Japanese parentheses（）in Japanese text, not half-width ()
10. Add blank lines around code blocks and lists
11. Commit per [Commit types used in this project](#git-workflow) (new page → `feat`)

### Adding a New CLI Tool Chain Guide

1. Create `<category>/<category>-<tool>.md` following the CLI Tool Chains pattern
2. Order sections: quick example → install → the command used most often → supporting concepts → `package.json` scripts → detailed config file
3. If the tool is part of a multi-step chain (e.g. TypeScript → rollup → clasp), align npm script names and directory layout with the sibling pages already in the repo
4. Verify every command and config sample actually runs — install the real packages in a scratch directory and execute them rather than trusting hand-written examples
5. Prefer basing examples on a real working project's config when one is available
6. Cross-link sibling pages with plain Markdown links, not in-page anchors
7. Run `task pre-commit` and `task docs:build` to validate
8. Commit per [Commit types used in this project](#git-workflow) (new page → `feat`)

### Adding a New Geant4 Guide

1. Create `geant4/geant4-<topic>-<item>.md` following the Geant4 pattern in Documentation Style Guidelines
2. Write the leaf page code-first: H1 `<目的>したい（`identifier`）`, `cpp` block, short explanation, then use-case H2s
3. Register the page in its parent hub's `{toctree}`. For a new category, add a hub page and an H2 with a `{toctree}` to `geant4-usage.md`
4. Link sibling pages with plain Markdown links and end with a `seealso` or `## リファレンス` list of Doxygen links
5. Run `task pre-commit` and `task docs:build`, and confirm there are no orphan-page warnings
6. Commit per [Commit types used in this project](#git-workflow) (new page → `feat`, e.g. `feat(geant4-<topic>): add <item> page`)

### Updating Version Information

- Check official release schedules
- Update version tables with: バージョン（Version）| リリース日（Release date）| サポート終了（End of support）| 特徴（Features）
- Use Japanese date format: YYYY年M月D日（e.g., 2025年11月13日）

### Building and Deploying

- **Read the Docs (automatic, canonical)**: Push to main → RTD builds automatically. RTD is the primary public site and the URL to link to
- **GitHub Pages (automatic, mirror)**: `.github/workflows/static.yml` builds with `make dirhtml` and deploys on every push to main (also runnable manually). It runs alongside RTD as a redundant mirror; do not treat it as the source of truth
- **PR check (automatic)**: `.github/workflows/pr_test.yml` runs `make dirhtml` on pull requests targeting main, which catches a broken Sphinx build before merge
- **Weekly changelog (automatic)**: `.github/workflows/update_changelog.yml` runs every Monday (UTC) and commits an updated `CHANGELOG.md` to main
- **Local preview**: `task docs:serve` (live reload), or `cd docs && make html`
- **PDF generation**: `task docs:pdf` or `make latexpdf` (output: `docs/_build/latex/`)
- **GitHub Release (automatic)**: Push a `v*` tag (e.g. via `task push:tags` after `task bump:patch`) →
  `.github/workflows/release.yml` creates a GitHub Release linking to `CHANGELOG.md`

### Cutting a Release

The full local sequence, from an up-to-date `main` with a clean working tree:

1. **Sync first**: `git pull --ff-only` so the bump lands on top of the latest `main`
   (the weekly `update_changelog.yml` workflow commits `chore: update changelog [skip ci]` to `main`,
   so `origin/main` often moves without a local commit)
2. **Preview**: `task bump:check` — dry-run showing `current → next` version, the tag to create,
   the detected increment, and the CHANGELOG entries that will be added. Writes nothing.
3. **Bump**: pick the task that matches the calendar move (see [Version Management Strategy](#version-management-strategy)):
   - `task bump:patch` — same month, routine (daily default)
   - `task bump:minor` (alias `task bump:month`) — first release of a new month
   - `task bump:major` (alias `task bump:year`) — first release of a new year

   Each runs `cz bump --check-consistency --changelog --increment <part>`, which updates
   `pyproject.toml` + `docs/source/conf.py` + `CHANGELOG.md`, makes a `bump: version X → Y` commit,
   and creates the `vY` tag locally. Pre-commit hooks run on that commit.
4. **Verify**: `git log --oneline -2` and `git tag -l "vY"` — confirm the bump commit and tag exist.
5. **Push**: `task push:tags` (`git push origin HEAD --tags`) pushes the `main` commit and the new tag.
   Pushing the `v*` tag triggers `.github/workflows/release.yml` → GitHub Release whose body links to `CHANGELOG.md`.

**Notes:**

- The bump commit and tag are made **only locally** — nothing is published until step 5.
- If `bump:check` reports `NoneIncrementExit` or "no eligible commits", there is nothing to release since the last tag.
- Never hand-edit `CHANGELOG.md` or the version fields; let commitizen own them.
- `task version` prints the latest tag (`git tag -l | sort -V | tail -n1`).

## Git Workflow

**Conventional Commit Format** (enforced by commitizen):

```text
<type>(<scope>): <subject>

<body (optional)>

<footer (optional)>
```

**Commit types used in this project:**

This is a **documentation-first project**: the CHANGELOG (auto-generated by commitizen) only surfaces `feat`, `fix`, and `refactor` commits under their respective headings. Use those three for changes to published content under `docs/source/`; use anything else for project-internal files that don't need a CHANGELOG entry.

| Type | When | In CHANGELOG? |
| --- | --- | --- |
| `feat()` | New page under `docs/source/` | Yes |
| `fix()` | Updates/corrections to an existing page under `docs/source/` (primary type here) | Yes |
| `refactor()` | Reorganizing existing content under `docs/source/` without changing its meaning | Yes |
| `docs()` | Meta documentation files: `AGENTS.md`, `CLAUDE.md`, `README.md` | No |
| `chore()` | Config/tooling files: `.pre-commit-config.yaml`, `pyproject.toml`, `Taskfile.yml`, GitHub Actions | No |
| `bump:` (no scope, not a conventional-commit type) | Version bump message auto-generated by `task bump` | Creates the version heading itself |

**Examples:**

- `feat(docker-example-fedora): add Fedora container documentation`
- `fix(docker-example-ubuntu): add characteristics section`
- `refactor(docker-example-wordpress): simplify to unified template structure`
- `docs(AGENTS): document commit type split`
- `chore(pre-commit): update hook versions`
- `bump: version 2025.11.6 → 2025.11.7`

**Branch strategy:**

1. Create feature branch from `main`
2. Make changes and commit with conventional format
3. Push to GitHub and create Pull Request
4. Automatic tests validate PR
5. Merge after tests pass

## Important Notes for Future Development

### Japanese Text Processing

- Always validate JTF style compliance with pre-commit hooks
- Common errors: spacing between Japanese/English, wrong punctuation marks
- Tools: Repository has linting for Japanese text via pre-commit

### Documentation Priority

- This is a **documentation project**, not a software project
- Content accuracy and clarity are paramount
- Always verify version numbers, dates, and support timelines
- Include practical examples users can copy-paste

### Sphinx/MyST Specific

- Use `# Heading` syntax (not over/underline)
- MyST admonitions: `:::{note}`, `:::{warning}`, `:::{tip}`
- Links to files: `[filename.ts](src/filename.ts)` markdown format
- Code blocks specify language: ` ```python`

### Dependencies

- Project requires Python ≥ 3.12
- Dev dependencies are managed via `[dependency-groups]` in `pyproject.toml` (PEP 735, uv)
- Groups: `dev` (analysis/dev tools), `docs` (sphinx-autobuild)
- Use `uv sync --all-groups` to install all groups
- Use `task deps:update` to keep dependencies current

### Update procedure

1. `task deps:outdated` — lists the direct dependencies (`uv tree --outdated --all-groups --depth 1`), annotating each package that has a newer version available
2. `task deps:update` — runs `uv sync --upgrade --all-groups`, upgrading every package within the version constraints in `pyproject.toml`
3. `task deps:audit` — runs `uv audit --preview-features audit-command` to check the updated lock for known vulnerabilities
4. Review `git diff uv.lock` (or `git status`) — direct dependencies with `>=` constraints usually leave `pyproject.toml` unchanged; only `uv.lock` is updated
5. Commit `uv.lock` with a message that lists each changed package and its old → new version:
   - Subject: `chore(deps): update <main packages> and N others`, naming the direct dependencies that moved (e.g. `chore(deps): update geodatasets, marimo, pandas, pydantic and 20 others`)
   - Body, grouped in this order:
     - `Direct dependencies (dev/docs groups):` for packages listed in `pyproject.toml`
     - `Transitive dependencies:` for everything else
     - Mark major version bumps with `(major)`
     - `Removed:` for packages that no longer appear in the lock
   - Build the list by comparing the `[[package]]` name/version pairs of `git show HEAD:uv.lock` and `uv.lock` (e.g. with a short `tomllib` script), so no package is missed
   - Example body line: `- python-dateutil: 3.0.0 -> 4.0.0 (major)`
6. Packages that don't move even after `deps:update` are usually pinned indirectly by another dependency's constraints (not a bug) — re-check with `task deps:outdated` after the next update cycle

### Version Management Strategy

This project uses **calendar-based semantic versioning** (YYYY.MM.PATCH):

**When to bump versions:**

- **PATCH**: After each `feat`/`fix`/`refactor` commit (see [Commit types](#git-workflow))
  - Use: `task bump:patch`
  - Example: `2025.11.6` → `2025.11.7`

- **MINOR**: When the calendar month changes（e.g., 2026.3.x → 2026.4.x）
  - Use: `task bump:minor`
  - Example: `2025.11.x` → `2025.12.0`
  - Usually done manually on the first commit of a new month

- **MAJOR**: When the calendar year changes（e.g., 2025.x.x → 2026.x.x）
  - Use: `task bump:major`
  - Example: `2025.x.x` → `2026.1.0`
  - Reset MINOR to 1 and PATCH to 0 when entering a new year

**Important constraints:**

- Do NOT use automatic increment detection (`cz bump` without `--increment`)
- All bumping is explicit via configured task commands
- MAJOR/MINOR bumps must be coordinated with the actual calendar date
- Each PATCH bump automatically creates a git tag and updates CHANGELOG

## Tag System

The repository uses `sphinx_tags` for categorizing content:

- Tags are assigned in front matter (YAML)
- Automatic tag index generation in `docs/source/_tags/`
- Useful for grouping related documentation across categories

## Sample Code Management

### Directory Structure

Code examples are managed centrally in `docs/examples/` and `marimo/`:

```text
docs/
├── examples/
│   ├── root/             ← C++/Python examples for ROOT
│   └── docker/           ← Docker Compose configurations
marimo/                   ← marimo apps (Python examples, Git-tracked .py)
    └── data/             ← data files used by the apps
docs/source/_static/marimo/  ← HTML exported from marimo/ (generated, committed)
```

### Using literalinclude in Documentation

To reference code examples in documentation files, use MyST's `literalinclude` directive:

````markdown
```{literalinclude} ../../examples/docker/ubuntu.yaml
---
language: yaml
---
```
````

**Important notes:**

- Paths are relative to `docs/source/`
- Use `../../examples/` to reference `docs/examples/` from within `docs/source/`
- Options are specified between `---` delimiters (YAML frontmatter style)
- All code examples in `docs/examples/` are automatically available for `literalinclude`

### Python Examples (marimo)

Python examples are [marimo](https://marimo.io/) apps stored as plain `.py` files in `marimo/`:

- **Source**: `marimo/python-<name>.py` (Git-tracked). Edit these files only.
- **Naming**: `python-<name>.py` for Python topics (so they do not shadow standard-library modules such as `re` or `random`), `root-<name>.py` for ROOT topics
- **Published**: each app is exported to HTML in `docs/source/_static/marimo/<name>.html` and linked from [python-marimo](docs/source/python/python-marimo.md)
- **Exceptions**: apps that need external services (`python-gitlab.py`, `python-pexpect.py`) and `root-pyroot.py` (PyROOT) are not exported; they stop with a message when their environment is missing

**Workflow:**

1. Create or edit `marimo/*.py`, then run `marimo check marimo/` to validate
2. Run `marimo edit marimo/<name>.py` to try it interactively
3. Run `task examples:export` to regenerate the HTML under `docs/source/_static/marimo/`
4. Commit the `.py` files and the regenerated HTML together

Apps are run with the project environment (`uv run python -m marimo ...`) so that the dev dependencies are available.
Apps that read data use paths relative to `marimo/` (for example `data/phyphox/`), so run them from that directory.

### Adding New Code Examples

1. **For Docker/ROOT examples**: Add `.yaml`, `.cpp`, `.py` files to `docs/examples/docker/` or `docs/examples/root/`
2. **For Python examples**: Add a `marimo/python-<name>.py` app, then run `task examples:export`
3. Update documentation to reference examples using `literalinclude` or link to the exported HTML
4. Pre-commit hooks automatically validate code syntax

### Configuration Files

- **pyproject.toml**: `marimo` is a dev dependency; the `marimo` CLI is run through `uv run`
- **.gitignore**: Excludes generated files that are not committed (none for marimo; the HTML is committed)
