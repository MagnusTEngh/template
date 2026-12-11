# Prek Hooks

The template standardizes on [Prek](https://github.com/prek/prek), a pre-commit framework implementation, as the single place where code quality checks are defined.

## The structure

- **One config**: the generated `.pre-commit-config.yaml` declares all hooks as `local` hooks pointing at scripts in `.prek/hooks/`.
- **One script per hook**: `.prek/hooks/<tool>.sh` invokes the tool with the project's runner (`uv run ...` for Python tools, direct binary calls for Nix tools, npm scripts for TypeScript tools).
- **Groups**: every hook is tagged with a `groups` value — the owning component, or `always` for markdownlint. This is the key to running the same config selectively: `prek run -a` runs everything, `prek run -a --group nix` runs one component's hooks, `prek run -a nixfmt` runs a single hook.
- **Component conditioning**: hook entries are wrapped in `{% if '<component>' in components %}` blocks, so a project with fewer components gets a smaller config.

## Why this shape

Defining hooks as local scripts (rather than pinning hook repos per tool) means the tool versions are managed by the project's own dependency managers — uv for Python tools, Nix for Nix tools, npm for TypeScript tools — and Renovate updates them like any other dependency. One mechanism owns versions; prek only orchestrates when they run.

It also means the same command serves three contexts:

1. **Local pre-commit** — prek runs the hooks automatically.
2. **CI per-hook jobs** — the generated `prek.yml` mirrors each hook as a workflow job with the identical command, so a red CI job corresponds to a hook you can run locally with the same invocation.
3. **Staged enforcement** — the Checks & Coverage workflow runs the Python lint group at the pre-commit stage and tests at the pre-push stage, separating fast feedback from slower verification.

## Extending

See [How-to: add a prek hook](../how-to/add-a-prek-hook.md). The rule of thumb: a hook exists if a script, a config entry with the right group, and a CI job (where applicable) all agree on the same command.

## Related

- [Components reference](../reference/components.md) — which hooks belong to which component.
