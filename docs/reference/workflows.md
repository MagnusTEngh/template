# Workflows

## This repository

`template-ci.yml` (Template CI) runs on pushes and pull requests to `main` and via `workflow_dispatch`, with two jobs:

- **Generate and check with all components** — installs Copier and Nix, generates a project with every component into `generated/`, commits it, then verifies: `uv sync --all-groups`, `npm install`, `nix flake check` and `nix build`, `prek run -a`, docs fragments (coverage, Python API via `gen_api_python.py`, Nix API via `nixdoc`), a full Zensical docs build, and assertions that the custom stylesheets, coverage table, and Python API page are present in the built site.
- **Docs without optional components** — generates with `components=["git"]` only, builds the docs with `uvx zensical build --clean`, and asserts the coverage and API pages are absent while the custom stylesheets are still published.

## Generated projects

| Workflow | Generated when | What it does |
|---|---|---|
| `docs.yml` (Docs) | always | Generates docs fragments (coverage, Python/Nix API), builds the Zensical site, publishes to GitHub Pages on `main` |
| `prek.yml` (Prek Hooks) | Python or TypeScript selected | One job per hook: markdownlint always, plus nix, Python, and TypeScript jobs per component |
| `tests.yml` (Checks & Coverage) | Python selected | `uv sync`, prek Python group (lint at pre-commit stage, tests at pre-push stage), coverage summary on the run page, `coverage-html` artifact |

The `prek.yml` jobs intentionally mirror the hook scripts in `.prek/hooks/`, so a hook behaves the same locally, at pre-commit, and in CI.
