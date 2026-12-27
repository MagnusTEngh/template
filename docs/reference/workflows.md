# Workflows

The workflow files are the source of truth for what each workflow does; this page says where to look. For the design rationale, see [../explanation/continuous-integration.md](../explanation/continuous-integration.md).

## This repository

| Workflow | File | Purpose |
|---|---|---|
| Template CI | [template-ci.yml](../../.github/workflows/template-ci.yml) | Generates projects (all components, and Git-only) and verifies them end to end; validates the generated Renovate config at every level |

## Generated projects

| Workflow | Template file | Generated when | Purpose |
|---|---|---|---|
| Docs | [docs.yml.jinja](../../template/.github/workflows/docs.yml.jinja) | always | Generates docs fragments, builds the Zensical site, deploys to Pages |
| Prek Hooks | [prek.yml.jinja](../../template/.github/workflows/prek.yml.jinja) | Nix, Python or TypeScript | One CI job per prek hook |
| Checks & Coverage | [tests.yml.jinja](../../template/.github/workflows/tests.yml.jinja) | Python | Lint at pre-commit stage, tests at pre-push stage, coverage summary and artifact |

The `prek.yml` jobs intentionally mirror the hook scripts in `.prek/hooks/`, so a hook behaves the same locally, at pre-commit, and in CI.
