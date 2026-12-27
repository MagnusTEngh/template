# Add a prek hook

Hooks live in the generated project's `.pre-commit-config.yaml` and run at pre-commit and in CI. See [../explanation/prek.md](../explanation/prek.md) for how the hook system is organized.

## 1. Add the hook script

Create `template/.prek/hooks/<hook>.sh`, executable, calling the tool the way CI should run it. Existing scripts are one-liners, for example `uv run ty check` for the Python `ty` hook.

## 2. Register it in the pre-commit config

Add an entry to `template/.pre-commit-config.yaml.jinja` inside the component's `{% if ... %}` block, or unguarded if it applies always (markdownlint and `llms-txt` are the always-on examples):

```yaml
      - id: <hook>
        name: <Human Name>
        entry: .prek/hooks/<hook>.sh
        language: script
        files: <file pattern>
        groups: [<component>]
```

The `groups` value enables `prek run -a --group <component>` and decides which CI workflow picks it up.

## 3. Add the CI job

For per-component hooks, add a job to `template/.github/workflows/prek.yml.jinja` guarded by the same `{% if '<component>' in components %}` block, installing the tool and running the same command the script uses. `pytest` is the exception: it runs in `template/.github/workflows/tests.yml.jinja`, which also publishes the coverage.

Reference actions by commit hash with the version in a comment, like the existing jobs do. Renovate updates both.

## 4. Document it

- Add the hook to the component's hook list in the root `README.md`.
- Add it to the hooks column in [../reference/components.md](../reference/components.md).

## 5. Verify

Generate a project with the component selected and run:

```bash
cd /tmp/template-test
uv run --project python prek run -a --show-diff-on-failure
```

Then confirm the hook fails when it should (introduce an offending file) and passes when clean.
