# Template

Repository template for projects.

## Documentation

Documentation for the template itself lives in [`docs/`](docs/index.md), organized by [Diataxis](https://diataxis.fr/): [tutorials](docs/tutorials/index.md) (create a new repo, migrate an existing one), [how-to guides](docs/how-to/index.md) (update projects, change components, contribute), [reference](docs/reference/index.md), and [explanations](docs/explanation/index.md) of each part. Preview locally with `uvx zensical serve` from the repository root.

## Template CI

`.github/workflows/template-ci.yml` generates this repository as a new project with **all components enabled** and verifies that:

- the generated Python environment builds (`uv sync --all-groups` in `python/`),
- the generated Nix flake evaluates and its default package builds (`nix flake check`, `nix build`),
- the generated docs build (`uvx zensical build --clean`), also with only the git component,
- every prek hook passes in the generated project (`prek run -a`).

## Common

pre-commit boilerplate, which includes tools for each component if applicable.

## Prek

This template uses [Prek](https://github.com/prek/prek) for pre-commit hooks. Each hook can be run individually and set as required independently in GitHub workflows. Hooks are organized by component and only included if the component is active.

## Components 

Self contained components that can be toggled. Docs are always included (see below).

### Git

Adds Git configuration files including `.gitattributes` for file handling and `.gitmessage` for commit message templates.

### Agents

Adds AGENTS.md boilerplate and instructions for adding agent skills and plugins. Skills are kept in `.agents/`, and `.claude` is a symlink to it for compatibility with Claude Code.

### Docs

Always included: a [Diataxis](https://diataxis.fr/)-structured docs/ folder built with [Zensical](https://zensical.org/). The quadrants are `tutorials/` (whole tasks taught start to finish), `how-to/` (task steps), `reference/` (lookup facts such as the glossary and coverage), and `explanation/` (architecture and ADRs). If agents are included, AGENTS.md points agents at the docs/ conventions to follow when maintaining it.

`docs/llms.txt` indexes every page for LLMs, built by the `llms-txt` prek hook from the `what` and `when` frontmatter of each page.

Custom CSS goes in `docs/assets/extra.css` and JS in `docs/assets/extra.js`; both are generated empty and only change the site once you fill them in (see `docs/how-to/customize-appearance.md`).

The docs site is built by the `Docs` workflow and published to `https://<owner>.github.io/<repo>/`. Answer no to `publish_docs` to only build it, for example in a private project.

Generators write Markdown fragments into the gitignored `.generated/` directory at the repo root; static pages pull them in with the Snippets extension (`--8<--`). The Python coverage page embeds the full per-file coverage table, and API reference pages are generated automatically (Python from docstrings via mkdocstrings, Nix from RFC 145 doc comments via nixdoc). Each active language owns one coverage section and one API page; a new language needs one generator step in `docs.yml`, one API page, plus nav and `exclude_docs` entries.

**Local Usage:**
- Preview locally: `uvx zensical serve`
- Build the site: `uvx zensical build --clean`
- With Python, zensical is pinned in the dev group and mkdocstrings-python in a `docs` group: `uv --project python run --all-groups zensical serve` (generate the fragments in `.generated/` first, see `docs/how-to/development.md`)

**One-time setup** (when publishing): Settings → Pages → Source: "GitHub Actions" (or `gh api -X POST repos/<owner>/<repo>/pages -f build_type=workflow`)

### Nix

Adds a flake.nix file to fill out with the project dependencies and devshells.

Prek hooks:

- **nixfmt**: Formats Nix files
- **statix**: Lints Nix files for common issues
- **deadnix**: Checks for dead code in Nix files

### Python

Consists of a uv project boilerplate for the project. Everything lives in `python/` (`python/src/`, `python/tests/`, `python/pyproject.toml`).

Prek hooks:

- **ty**: Type checking with ty
- **pytest**: Runs Python tests
- **ruff**: Lints Python files
- **ruff-format**: Formats Python files

**Test Coverage:**

- Locally: `cd python && pytest`, then open `python/htmlcov/index.html`
- On GitHub: the coverage summary table appears on each workflow run page, PR runs upload the HTML as the `coverage-html` artifact, and, with `publish_docs` on, pushes to main publish the full report linked from the docs coverage page (`https://<owner>.github.io/<repo>/coverage/python/`)

### TypeScript

Consists of an npm project in `ts/` using TypeScript, Vitest and Biome. Everything lives in `ts/`.

Prek hooks:

- **tsc**: Type checking with tsc
- **vitest**: Runs TypeScript tests
- **biome-lint**: Lints TypeScript files
- **biome-format**: Formats TypeScript files
