# Migrate an existing repo to the template

In this tutorial you apply the template to an existing repository, reconcile it with your existing code, and finish with a project that can receive template updates with `copier update`.

The migration runs `copier copy` against the existing checkout. Copier keeps files it does not know about and writes the template files next to them, so the migration happens as a reviewable Git change.

## Prerequisites

- [uv](https://docs.astral.sh/uv/) installed
- The existing repository has a clean working tree and a committed state

## 1. Decide which components you need

Review the component list in [../reference/components.md](../reference/components.md). Select only what the project actually uses; the Docs component is always included.

## 2. Create a migration branch

```bash
cd existing-repo
git switch -c migrate-to-template
```

Everything Copier writes lands in this branch and stays reviewable.

## 3. Run Copier into the existing checkout

```bash
uvx copier copy --trust gh:MagnusTEngh/template . --data project_name="Existing Repo"
```

Answer the component, Renovate and docs publishing prompts. Existing files that collide with template files are overwritten, so check what changed:

```bash
git status
git diff
```

If a pre-existing file was overwritten, restore it and merge by hand:

```bash
git checkout -- <path>
```

## 4. Reconcile the project structure

The template assumes fixed locations. Move your code into them and remove placeholders:

- Python: move your package into `python/src/`, tests into `python/tests/`, and merge your metadata into `python/pyproject.toml` (the template pins coverage, pytest, ruff, and ty settings there). Delete `python/src/main.py` and `python/tests/test_main.py`.
- TypeScript: move sources into `ts/src/`, tests into `ts/tests/`, and merge dependencies into `ts/package.json`. Delete the placeholder `ts/src/index.ts` and its test.
- Nix: fill in `flake.nix` with your build — the generated default package is a `pkgs.hello` placeholder.
- Pre-existing `.gitignore` entries: merge anything missing into the generated `.gitignore` and delete the old one.
- CI: remove your old workflow files if the generated ones in `.github/workflows/` replace them.

## 5. Verify

Run the checks for each selected component, for example with Python:

```bash
cd python
uv sync --all-groups
uv run pytest
cd ..
```

Then run all hooks:

```bash
uv run --project python prek run -a
```

Fix whatever the hooks report before committing.

## 6. Commit

```bash
git add -A
git commit -m "Migrate to template"
git push -u origin migrate-to-template
```

Open a pull request, let CI run, and merge after review.

## 7. Confirm updates will work

The migration wrote `.copier-answers.yml` at the repo root. Commit it — it records the template source, the template version, and your answers, and [how-to/update-a-project.md](../how-to/update-a-project.md) depends on it.

## Next steps

- [how-to/customize-after-generation.md](../how-to/customize-after-generation.md) — adapt the generated configuration to the project.
- [how-to/update-a-project.md](../how-to/update-a-project.md) — pull in template improvements from now on.
