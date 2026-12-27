# Prek Hooks

The template standardizes on [Prek](https://github.com/prek/prek) as the single place where code quality checks are defined: one config (the generated `.pre-commit-config.yaml`), one script per hook (`.prek/hooks/<tool>.sh`), and one group tag per hook — the owning component, or `always` for markdownlint and `llms-txt`. Hook entries are wrapped in `{% if '<component>' in components %}` blocks, so a project with fewer components gets a smaller config.

## Why this shape

Defining hooks as local scripts means tool versions are managed by the project's own dependency managers — uv for Python tools, Nix for Nix tools, npm for TypeScript tools — and Renovate updates them like any other dependency. One mechanism owns versions; prek only orchestrates when hooks run.

The same command therefore serves three contexts: local pre-commit, the per-hook CI jobs in the generated `prek.yml` (so a red CI job is a hook you can run locally, identically), and staged enforcement in the Checks & Coverage workflow, which runs lint at the pre-commit stage and tests at pre-push to separate fast feedback from slower verification.

## Extending

See [How-to: add a prek hook](../how-to/add-a-prek-hook.md). The rule of thumb: a hook exists when a script, a config entry with the right group, and a CI job all agree on the same command.

## Related

- [Components reference](../reference/components.md) — which hooks belong to which component.
