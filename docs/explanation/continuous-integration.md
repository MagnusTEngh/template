# Continuous Integration

CI exists at two levels: the template verifies itself by generating and checking whole projects, and generated projects get their own workflows from the template.

## Template CI (this repository)

`.github/workflows/template-ci.yml` is the template's safety net. It does not test the template files directly; it tests the projects they produce.

- **All-components job** — generates a project with every component enabled, commits it, and then verifies it the way a user would experience it: the Python environment syncs, the TypeScript dependencies install, the Nix flake evaluates and builds (`nix flake check`, `nix build`), every prek hook passes, the docs fragments generate, the docs site builds, and assertions confirm the custom stylesheets, the coverage table, and the Python API page actually appear in the built HTML.
- **Docs-minimal job** — generates with only the Git component and asserts the docs still build and that the language-specific pages are absent. This catches the failure mode where docs pages depend on components the project does not have.

Because the generation uses the checked-out working tree, a pull request is validated against the exact files it changes — the PR is effectively a trial run of the template.

## Workflows a generated project receives

Three workflows are generated conditionally (see [workflows reference](../reference/workflows.md)):

- **Docs** — always. Generates the fragments, builds with Zensical, deploys to Pages from `main`.
- **Prek Hooks** — with Python or TypeScript. One job per hook, each the same command as the local hook script.
- **Checks & Coverage** — with Python. Sync, staged prek (lint at pre-commit, tests at pre-push), coverage summary and HTML artifact.

## The design idea

There is deliberately a single definition of each check: the prek hook script. Locally, at pre-commit, and in CI, the same command runs, so "works on my machine" and "works in CI" stop being different claims. Template CI's job is to keep that promise true for every combination of components a user can select.

## Related

- [Prek hooks](prek.md)
- [Docs component](components/docs.md)
