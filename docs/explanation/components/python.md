# Python Component

The Python component generates a uv-based project entirely under `python/` — src, tests, and scripts — so Python never mixes with files from other components at the repository root. Tool configuration (coverage, pytest, ruff, ty) lives in [`python/pyproject.toml.jinja`](../../../template/python/pyproject.toml.jinja), the source of truth for thresholds and settings.

## Quality gates, wired two ways

ty, pytest, ruff (with Google-convention pydocstyle), and ruff-format each exist as a prek hook and a CI job — the same command everywhere. `pytest` runs in the Tests & Coverage workflow, the others in Prek Hooks. The hook mapping is in the [components reference](../../reference/components.md); the shape of the system is in [prek hooks](../prek.md).

## Coverage

Branch coverage over `src/` with a hard threshold, always producing terminal and HTML reports. CI appends a summary to the run page, uploads the HTML report on PRs, and the Docs workflow publishes the full report with the coverage page linking to it.

## Design notes

- uv was chosen over pip/poetry for speed, lockfiles, and dependency groups; the Renovate `pep621` manager covers `pyproject.toml` and `uv.lock`.
- Everything under `python/` is what lets the Python and TypeScript components coexist.

## Related

- [TypeScript component](typescript.md)
- [Docs component](docs.md) — the API and coverage pages this component feeds.
