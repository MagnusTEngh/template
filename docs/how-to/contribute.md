# Contribute to the Template

Contributor guide for the template repository. The working rules live in `AGENTS.md` at the repository root — the source of truth: branches and PRs for all changes, separate commits per task, no destructive Git actions, ask before impactful decisions.

## Repository layout

- `copier.yml` — questions, defaults, and the `_exclude` rules that toggle components.
- `template/` — everything a generated project receives (`.jinja` files are rendered, the rest copied verbatim).
- `.github/workflows/template-ci.yml` — generates and verifies projects; see [../explanation/continuous-integration.md](../explanation/continuous-integration.md).
- `docs/` — documentation for the template itself (not copied into generated projects).

## Test your changes locally

Generate a project from your working tree (no push needed) and exercise what your change affects:

```bash
cd /path/to/template-repo
uvx copier copy --trust --defaults --vcs-ref HEAD \
  --data project_name="test" \
  --data 'components=["git","nix","python","typescript","agents","renovate"]' \
  . /tmp/template-test
```

`--vcs-ref HEAD` makes Copier use your working tree, including uncommitted changes. Without it, Copier uses the latest release tag.

Then, in `/tmp/template-test`, run the checks for the components involved — for example `uv sync --all-groups` in `python/`, `uvx prek run -a`, and `uvx zensical build --clean`. Also generate with `--data 'components=["git"]'` when you touch exclusions or docs.

Local checks are for fast feedback; Template CI is the gate.

## Documentation

Preview these docs with `uvx zensical serve` from the repository root. Put new documents in the Diataxis quadrant matching their single purpose, add them to that quadrant's `index.md`, and link to primary sources instead of restating them.
