# Python Component

The Python component generates a uv-based project entirely under `python/`, so Python never mixes with files from other components at the repository root.

## Layout

- `python/pyproject.toml` — project metadata plus dependency groups: `dev` (pytest, pytest-cov, prek, ruff, ty, zensical) and `docs` (mkdocstrings-python). Pinning the docs tooling here is why the docs build uses `uv --project python run --all-groups zensical ...` and why Renovate updates it.
- `python/src/<project>/` — the import package, with a placeholder `main.py`.
- `python/tests/` — pytest tests with a placeholder test.
- `python/scripts/gen_api_python.py` — writes the mkdocstrings fragment for the API docs page into `.generated/`.

## Quality gates, all wired three ways

The same checks run locally (prek hooks), at pre-commit in CI, and as separate workflow jobs:

| Tool | Hook | Role |
|---|---|---|
| ty | `ty` | static type checking |
| pytest | `pytest` | tests, run at the pre-push stage and in the Checks & Coverage workflow |
| ruff | `ruff` | linting, with pydocstyle (Google convention) enforced via the `D` rules |
| ruff-format | `ruff-format` | formatting |

## Coverage

Branch coverage over `src/`, `show_missing` on, `fail_under = 80`. The pytest addopts always produce terminal and HTML reports; CI appends a Markdown summary to the run page, uploads the HTML report as an artifact on PRs, and the Docs workflow publishes the full report under the site with the coverage table page linking to it.

## Workflow integration

Selecting Python generates `.github/workflows/tests.yml` (Checks & Coverage): `uv sync --all-groups` with locking (`UV_LOCKED=1`), prek in two stages, the coverage summary, and the artifact. Template CI additionally verifies the whole chain end-to-end in the template itself.

## Design notes

- uv was chosen over pip/poetry for speed, lockfiles, and first-class dependency groups; the Renovate `pip` manager covers `pyproject.toml` and `uv.lock`.
- Everything living under `python/` is what makes the Python and TypeScript components coexist cleanly.

## Related

- [TypeScript component](typescript.md) — the parallel structure.
- [Docs component](docs.md) — API and coverage pages fed by this component.
