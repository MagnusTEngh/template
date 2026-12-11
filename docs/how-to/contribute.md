# Contribute to the template

This is the contributor guide for the template repository. Repository rules from `AGENTS.md` apply to all contributions.

## Repository layout

- `copier.yml` — questions, defaults, and the `_exclude` rules that toggle components.
- `template/` — everything a generated project receives (`.jinja` files are rendered, the rest copied verbatim).
- `.github/workflows/template-ci.yml` — generates projects with all components and with Git only, and verifies them.
- `docs/` — this documentation, for the template itself (not copied into generated projects).
- `README.md` — documents the components; keep it in sync when they change.

## Workflow

- Work on a branch and open a pull request; do not push directly to `main`.
- Use separate commits per task and no destructive Git actions.
- Ask before making impactful decisions.

## Test your changes locally

Generate a project from your working tree (no push needed) and run the same checks as Template CI:

```bash
cd /path/to/template-repo
uvx copier copy --trust --defaults \
  --data project_name="test" \
  --data 'components=["git","nix","python","typescript","agents","renovate"]' \
  . /tmp/template-test
```

Then, in `/tmp/template-test`, exercise what your change affects:

```bash
cd /tmp/template-test/python && uv sync --all-groups
uv run --project python prek run -a
uvx zensical build --clean
```

Template CI runs the full matrix on every pull request — all components (Python env, Nix flake check/build, prek, docs with generated fragments, custom stylesheet assertions) plus a docs-only build with just the Git component. Local checks are for fast feedback; CI is the gate.

Also generate with a minimal component set when you touch exclusions or docs:

```bash
uvx copier copy --trust --defaults \
  --data project_name="min" --data 'components=["git"]' \
  . /tmp/template-min
```

## Preview this documentation

```bash
uvx zensical serve
```

from the repository root; `site/` is gitignored.

## Documentation rules

Put new documents in the Diataxis quadrant matching their single purpose (`tutorials/`, `how-to/`, `reference/`, `explanation/`), add them to that quadrant's `index.md`, and follow the conventions in `template/docs/reference/documentation-rules.md`.

## Commit style

Short imperative subjects such as `Add Python component docs`; separate commits per task.
