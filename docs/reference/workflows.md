# Workflows

The workflow files are the source of truth for what each workflow does; this page says where to look. For the design rationale, see [../explanation/continuous-integration.md](../explanation/continuous-integration.md).

## This repository

| Workflow | File | Purpose |
|---|---|---|
| Template CI | [template-ci.yml](../../.github/workflows/template-ci.yml) | Generates projects (all components, Git-only, Nix without Python, and with docs publishing on and off) and verifies them; validates the generated Renovate config at every level |

## Generated projects

| Workflow | Template file | Generated when | Purpose |
|---|---|---|---|
| Docs | [docs.yml.jinja](../../template/.github/workflows/docs.yml.jinja) | always | Generates docs fragments, builds the Zensical site, deploys to Pages unless `publish_docs` is `false` |
| Prek Hooks | [prek.yml.jinja](../../template/.github/workflows/prek.yml.jinja) | Nix, Python or TypeScript | One CI job per prek hook, except `pytest` |
| Tests & Coverage | [tests.yml.jinja](../../template/.github/workflows/tests.yml.jinja) | Python | Runs `pytest`, coverage summary and artifact |

The `prek.yml` jobs intentionally mirror the hook scripts in `.prek/hooks/`, so a hook behaves the same locally, at pre-commit, and in CI.
