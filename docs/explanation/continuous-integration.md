# Continuous Integration

CI exists at two levels: the template verifies itself by generating and checking whole projects, and generated projects get their own workflows from the template.

## Template CI (this repository)

`.github/workflows/template-ci.yml` is the template's safety net. It does not test the template files directly; it tests the projects they produce, in five jobs: one generates a project with every component and verifies it the way a user would experience it, one generates with only the Git component and asserts the docs still build while the language-specific pages are absent, one generates with Nix but not Python and runs the generated Docs workflow's Nix step, one generates with docs publishing on and off and compares the two Docs workflows, and one runs Renovate's config validator on the generated `renovate.json` for every update level and component combination. See [the workflow file](../../.github/workflows/template-ci.yml) for the exact steps and assertions.

Because the generation uses the checked-out working tree, a pull request is validated against the exact files it changes — the PR is effectively a trial run of the template.

## Workflows a generated project receives

Three workflows are generated conditionally; the [workflows reference](../reference/workflows.md) links each to its template file:

- **Docs** — always.
- **Prek Hooks** — with Nix, Python or TypeScript.
- **Tests & Coverage** — with Python.

## The design idea

There is deliberately a single definition of each check: the prek hook script. Locally, at pre-commit, and in CI, the same command runs, so "works on my machine" and "works in CI" stop being different claims. Template CI's job is to keep that promise true for every combination of components a user can select.

## Related

- [Prek hooks](prek.md)
- [Docs component](components/docs.md)
